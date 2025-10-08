# tests/test_inference.py
from src.inference import FillMaskModel

def test_prediction():
    model = FillMaskModel()
    results = model.predict("The capital of France is [MASK].", top_k=3)
    assert len(results) == 3
    assert any("paris" in r["token_str"].lower() for r in results)
