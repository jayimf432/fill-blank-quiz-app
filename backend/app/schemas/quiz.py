from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class QuizConfig(BaseModel):
    difficulty: str = Field(..., pattern="^(easy|medium|hard)$")
    numQuestions: int = Field(..., ge=1, le=20, alias="numQuestions")
    topic: Optional[str] = None

    class Config:
        populate_by_name = True


class Question(BaseModel):
    id: str
    question: str
    answer: str
    difficulty: str


class QuizGenerateResponse(BaseModel):
    questions: List[Question]


class PredictionResult(BaseModel):
    token: str
    score: float


class ValidateAnswerRequest(BaseModel):
    question: str
    userAnswer: str = Field(..., alias="userAnswer")

    class Config:
        populate_by_name = True


class ValidateAnswerResponse(BaseModel):
    predictions: List[PredictionResult]


class QuizAnswer(BaseModel):
    questionId: str = Field(..., alias="questionId")
    userAnswer: str = Field(..., alias="userAnswer")
    isCorrect: bool = Field(..., alias="isCorrect")
    predictions: List[PredictionResult]

    class Config:
        populate_by_name = True


class SaveQuizRequest(BaseModel):
    score: int
    totalQuestions: int = Field(..., alias="totalQuestions")
    difficulty: str
    topic: Optional[str] = None
    timeTaken: int = Field(..., alias="timeTaken")
    answers: List[QuizAnswer]

    class Config:
        populate_by_name = True


class QuizHistoryResponse(BaseModel):
    id: str
    difficulty: str
    topic: Optional[str]
    score: int
    totalQuestions: int = Field(..., alias="totalQuestions")
    timeTaken: int = Field(..., alias="timeTaken")
    createdAt: datetime = Field(..., alias="createdAt")

    class Config:
        populate_by_name = True
        from_attributes = True
