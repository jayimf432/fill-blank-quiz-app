from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.schemas.quiz import (
    QuizConfig,
    QuizGenerateResponse,
    ValidateAnswerRequest,
    ValidateAnswerResponse,
    SaveQuizRequest,
    QuizHistoryResponse,
)
from app.services.ml_service import ml_service
from app.core.database import get_db
from app.models.quiz import QuizAttempt

router = APIRouter()


@router.post("/generate", response_model=QuizGenerateResponse)
async def generate_quiz(config: QuizConfig):
    """Generate quiz questions using Gemini and BERT"""
    try:
        questions = await ml_service.generate_quiz(
            difficulty=config.difficulty,
            num_questions=config.numQuestions,
            topic=config.topic
        )
        return QuizGenerateResponse(questions=questions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/validate", response_model=ValidateAnswerResponse)
async def validate_answer(request: ValidateAnswerRequest):
    """Validate answer using BERT model"""
    try:
        predictions = await ml_service.validate_answer(
            question=request.question,
            user_answer=request.userAnswer
        )
        return ValidateAnswerResponse(predictions=predictions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/save")
async def save_quiz(
    request: SaveQuizRequest,
    db: AsyncSession = Depends(get_db)
):
    """Save quiz attempt (requires authentication in production)"""
    try:
        # In production, get user_id from JWT token
        # For now, we'll use a placeholder
        user_id = "guest"

        quiz_attempt = QuizAttempt(
            user_id=user_id,
            difficulty=request.difficulty,
            topic=request.topic,
            score=request.score,
            total_questions=request.totalQuestions,
            time_taken=request.timeTaken,
            answers=[answer.model_dump() for answer in request.answers]
        )

        db.add(quiz_attempt)
        await db.commit()
        await db.refresh(quiz_attempt)

        return {"message": "Quiz saved successfully", "id": quiz_attempt.id}
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history", response_model=List[QuizHistoryResponse])
async def get_quiz_history(
    db: AsyncSession = Depends(get_db),
    limit: int = 10
):
    """Get quiz history (requires authentication in production)"""
    try:
        # In production, get user_id from JWT token
        user_id = "guest"

        from sqlalchemy import select
        from app.models.quiz import QuizAttempt

        result = await db.execute(
            select(QuizAttempt)
            .where(QuizAttempt.user_id == user_id)
            .order_by(QuizAttempt.created_at.desc())
            .limit(limit)
        )
        attempts = result.scalars().all()

        return [
            QuizHistoryResponse(
                id=attempt.id,
                difficulty=attempt.difficulty,
                topic=attempt.topic,
                score=attempt.score,
                totalQuestions=attempt.total_questions,
                timeTaken=attempt.time_taken,
                createdAt=attempt.created_at
            )
            for attempt in attempts
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
