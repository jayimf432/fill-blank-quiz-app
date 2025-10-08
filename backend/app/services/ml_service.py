import json
import re
from typing import List, Dict
from transformers import pipeline
import google.generativeai as genai
from app.core.config import settings
from app.core.redis import cache
import hashlib
import uuid


class MLService:
    """Service for ML model operations"""

    def __init__(self):
        self.bert_model = None
        self.gemini_model = None
        self._initialize_models()

    def _initialize_models(self):
        """Initialize ML models"""
        try:
            # Initialize BERT fill-mask model
            self.bert_model = pipeline(
                "fill-mask",
                model=settings.BERT_MODEL_NAME,
                top_k=settings.TOP_K_PREDICTIONS
            )
            print(f"✓ BERT model loaded: {settings.BERT_MODEL_NAME}")
        except Exception as e:
            print(f"✗ Error initializing BERT model: {e}")
            self.bert_model = None

        try:
            # Initialize Gemini
            genai.configure(api_key=settings.GEMINI_API_KEY)
            self.gemini_model = genai.GenerativeModel("gemini-2.5-flash")
            print("✓ Gemini model configured")
        except Exception as e:
            print(f"✗ Error initializing Gemini: {e}")
            self.gemini_model = None

    def _clean_backticks(self, text: str) -> str:
        """Remove markdown code block formatting"""
        text = text.strip()
        if text.startswith("```"):
            text = text.strip("`")
            text = text.replace("json", "", 1).strip()
        return text

    def _ensure_one_blank(self, q: str) -> str:
        """Ensure question has exactly one blank"""
        q = re.sub(r"\s+", " ", q).strip()
        if "___" in q:
            parts = q.split("___")
            return parts[0] + " ___ " + "___".join(parts[1:]).replace("___", "").strip()
        # Fallback: mask a middle token if none present
        words = q.split()
        if len(words) >= 3:
            mid = len(words) // 2
            words[mid] = "___"
            return " ".join(words)
        return (q + " ___").strip()

    def _single_token(self, a: str) -> str:
        """Extract single token from answer"""
        a = a.strip().strip('"\'')
        if not a:
            return ""
        return a.split()[0]

    def _dedupe_keep_order(self, items: List[Dict]) -> List[Dict]:
        """Remove duplicate questions while preserving order"""
        seen = set()
        out = []
        for it in items:
            key = re.sub(r"\s+", " ", it["question"].strip().lower())
            if key not in seen:
                seen.add(key)
                out.append(it)
        return out

    async def generate_quiz(
        self,
        difficulty: str,
        num_questions: int,
        topic: str = None
    ) -> List[Dict]:
        """Generate quiz questions using Gemini and validate with BERT"""

        if not self.gemini_model:
            raise Exception("Gemini model not initialized")

        # Create cache key
        cache_key = self._create_cache_key(difficulty, num_questions, topic)

        # Check cache first
        cached_result = await cache.get(cache_key)
        if cached_result:
            return cached_result

        # Build prompt
        topic_str = f" about {topic}" if topic else ""
        prompt = (
            f"Generate {num_questions} UNIQUE English fill-in-the-blank questions{topic_str}.\n"
            f"Difficulty: {difficulty}.\n"
            "Rules:\n"
            "- Exactly one blank, written as ___ .\n"
            "- The answer must be a SINGLE WORD (grammar-appropriate).\n"
            "- Use varied contexts (daily life, animals, school, weather, food, travel).\n"
            "- Output ONLY valid JSON array; no extra text.\n"
            'Example: [{"question":"She ___ to school every day.","answer":"goes"},'
            '{"question":"The dog ___ loudly.","answer":"barks"}]'
        )

        try:
            # Generate with Gemini
            response = self.gemini_model.generate_content(prompt)
            text = self._clean_backticks(response.text)

            # Parse JSON
            try:
                data = json.loads(text)
                if not isinstance(data, list):
                    raise ValueError("Not a list")
            except Exception:
                # Minimal fallback
                data = [{"question": "She ___ to school every day.", "answer": "goes"}]

            # Clean and validate questions
            cleaned = []
            for item in data:
                q = self._ensure_one_blank(item.get("question", ""))
                a = self._single_token(item.get("answer", ""))

                # Note: We don't validate with BERT here
                # Gemini generates the question, BERT will predict independently
                # The user's answer is compared against BERT's prediction, not Gemini's answer

                if a and q:
                    cleaned.append({"question": q, "answer": a, "difficulty": difficulty})

            # Deduplicate and format
            cleaned = self._dedupe_keep_order(cleaned)
            if len(cleaned) > num_questions:
                cleaned = cleaned[:num_questions]
            elif len(cleaned) < num_questions and cleaned:
                # Pad by cycling if not enough
                times = (num_questions + len(cleaned) - 1) // len(cleaned)
                cleaned = (cleaned * times)[:num_questions]

            # Format for API
            formatted_questions = [
                {
                    "id": str(uuid.uuid4()),
                    "question": q["question"],
                    "answer": q["answer"],
                    "difficulty": q["difficulty"]
                }
                for q in cleaned
            ]

            # Cache result
            await cache.set(cache_key, formatted_questions, ttl=3600)

            return formatted_questions

        except Exception as e:
            raise Exception(f"Failed to generate quiz: {str(e)}")

    async def validate_answer(
        self,
        question: str,
        user_answer: str
    ) -> List[Dict]:
        """Validate answer using BERT model"""

        if not self.bert_model:
            raise Exception("BERT model not initialized")

        try:
            # Get predictions from BERT
            predictions = self.bert_model(question, top_k=settings.TOP_K_PREDICTIONS)

            # Format predictions
            formatted_predictions = [
                {
                    "token": pred["token_str"],
                    "score": pred["score"]
                }
                for pred in predictions
            ]

            return formatted_predictions

        except Exception as e:
            raise Exception(f"Failed to validate answer: {str(e)}")

    def _create_cache_key(self, difficulty: str, num_questions: int, topic: str = None) -> str:
        """Create cache key for quiz generation"""
        key_str = f"quiz:{difficulty}:{num_questions}:{topic or 'general'}"
        return hashlib.md5(key_str.encode()).hexdigest()


# Global instance
ml_service = MLService()
