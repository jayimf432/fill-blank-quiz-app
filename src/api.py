# src/api.py
from src.generator import generate_questions
from src.inference import FillMaskModel
from fastapi import FastAPI
from pydantic import BaseModel
from src.inference import FillMaskModel

app = FastAPI(title="Fill-in-the-Blank API")
model = FillMaskModel()

class Query(BaseModel):
    text: str
    top_k: int = 5

@app.post("/predict")
def predict(query: Query):
    return {"predictions": model.predict(query.text, query.top_k)}


@app.get("/generate-quiz")
def generate_quiz(difficulty: str = "easy", n: int = 10):
    """
    Generate N fill-in-the-blank questions and let our model solve them.
    Returns: questions, ground truth, predictions, score
    """
    solver = FillMaskModel()
    questions = generate_questions(difficulty, n)

    results = []
    correct = 0

    for q in questions:
        masked_q = q["question"].replace("___", "[MASK]")
        preds = solver.predict(masked_q)
        top_pred = preds[0]["token_str"]

        is_correct = top_pred.lower() == q["answer"].lower()
        correct += int(is_correct)

        results.append({
            "question": q["question"],
            "answer": q["answer"],
            "prediction": top_pred,
            "correct": is_correct,
            "alternatives": preds
        })

    score = round((correct / len(questions)) * 100, 2)

    return {"difficulty": difficulty, "score": score, "results": results}


@app.get("/health")
def health():
    return {"status": "ok"}
