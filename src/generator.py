# import streamlit as st
# import json
# import google.generativeai as genai

# # Load API key from Streamlit secrets
# API_KEY = st.secrets["GEMINI_API_KEY"]
# genai.configure(api_key=API_KEY)

# # Use the lightweight but fast model
# model = genai.GenerativeModel("gemini-1.5-flash")


# def generate_questions(difficulty: str = "easy", n: int = 5):
#     """
#     Generate fill-in-the-blank questions using Gemini.
#     Returns a list of {question, answer, difficulty}.
#     """
#     prompt = (
#         f"Generate {n} English fill-in-the-blank questions.\n"
#         f"Difficulty: {difficulty}.\n"
#         "Rules:\n"
#         "- Each question must contain exactly ONE blank, represented as ___ .\n"
#         "- Each answer must be a SINGLE WORD (no phrases).\n"
#         "- Questions should be diverse (daily life, animals, school, weather, food, etc.).\n"
#         "- Output ONLY valid JSON. No explanations, no extra text.\n"
#         "The format must be like this:\n"
#         '[{\"question\": \"She ___ to school.\", \"answer\": \"goes\"}, '
#         '{\"question\": \"The dog ___ loudly.\", \"answer\": \"barks\"}]'
#     )

#     response = model.generate_content(prompt)

#     # Extract raw text
#     text = response.text.strip()

#     # Sometimes Gemini wraps with ```json ... ```
#     if text.startswith("```"):
#         text = text.strip("`").replace("json", "").strip()

#     try:
#         qs = json.loads(text)
#     except Exception:
#         qs = [{"question": "She ___ to school.", "answer": "goes", "difficulty": difficulty}]

#     # Add difficulty field
#     for q in qs:
#         q["difficulty"] = difficulty

#     return qs



# src/generator.py
import json
import re
from typing import List, Dict
import streamlit as st
import google.generativeai as genai

API_KEY = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

def _clean_backticks(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        text = text.strip("`")
        text = text.replace("json", "", 1).strip()
    return text

def _ensure_one_blank(q: str) -> str:
    q = re.sub(r"\s+", " ", q).strip()
    if "___" in q:
        # collapse to a single blank if multiple
        parts = q.split("___")
        return parts[0] + " ___ " + "___".join(parts[1:]).replace("___", "").strip()
    # fallback: mask a middle token if none present
    words = q.split()
    if len(words) >= 3:
        mid = len(words) // 2
        words[mid] = "___"
        return " ".join(words)
    return (q + " ___").strip()

def _single_token(a: str) -> str:
    a = a.strip().strip('"\'')

    # single word only
    if not a:
        return ""
    return a.split()[0]

def _dedupe_keep_order(items: List[Dict]) -> List[Dict]:
    seen = set()
    out = []
    for it in items:
        key = re.sub(r"\s+", " ", it["question"].strip().lower())
        if key not in seen:
            seen.add(key)
            out.append(it)
    return out

def generate_questions(difficulty: str = "easy", n: int = 5, solver=None, top_k: int = 5) -> List[Dict]:
    """
    Gemini generator that (optionally) uses `solver` (your BERT fill-mask model)
    to auto-correct odd answers. Returns a list of {question, answer, difficulty}.
    """
    prompt = (
        f"Generate {n} UNIQUE English fill-in-the-blank questions.\n"
        f"Difficulty: {difficulty}.\n"
        "Rules:\n"
        "- Exactly one blank, written as ___ .\n"
        "- The answer must be a SINGLE WORD (grammar-appropriate).\n"
        "- Use varied contexts (daily life, animals, school, weather, food, travel).\n"
        "- Output ONLY valid JSON array; no extra text.\n"
        'Example: [{"question":"She ___ to school every day.","answer":"goes"},'
        '{"question":"The dog ___ loudly.","answer":"barks"}]'
    )

    resp = model.generate_content(prompt)
    text = _clean_backticks(resp.text)

    try:
        data = json.loads(text)
        if not isinstance(data, list):
            raise ValueError("Not a list")
    except Exception:
        # minimal fallback to keep app running
        data = [{"question": "She ___ to school every day.", "answer": "goes"}]

    cleaned = []
    for item in data:
        q = _ensure_one_blank(item.get("question", ""))
        a = _single_token(item.get("answer", ""))

        # optional auto-correct with solver
        if solver is not None:
            masked = q.replace("___", "[MASK]")
            try:
                preds = solver.predict(masked, top_k=top_k)
                cand = [p["token_str"].strip() for p in preds]
                if not a or all(a.lower() != c.lower() for c in cand):
                    a = cand[0] if cand else a
            except Exception:
                pass

        if a:
            cleaned.append({"question": q, "answer": a, "difficulty": difficulty})

    cleaned = _dedupe_keep_order(cleaned)
    if len(cleaned) > n:
        cleaned = cleaned[:n]
    elif len(cleaned) < n and cleaned:
        # pad by cycling if Gemini returns too few
        times = (n + len(cleaned) - 1) // len(cleaned)
        cleaned = (cleaned * times)[:n]

    return cleaned

