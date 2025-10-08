# src/inference.py
from transformers import AutoTokenizer, AutoModelForMaskedLM, pipeline
from src.config import MODEL_NAME, TOP_K

class FillMaskModel:
    def __init__(self, model_name: str = MODEL_NAME):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForMaskedLM.from_pretrained(model_name)
        self.unmasker = pipeline("fill-mask", model=self.model, tokenizer=self.tokenizer)

    def predict(self, text: str, top_k: int = TOP_K):
        results = self.unmasker(text, top_k=top_k)
        return [
            {"token_str": r["token_str"], "score": float(r["score"]), "sequence": r["sequence"]}
            for r in results
        ]
