"""
Quiz router for generating and managing quizzes.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..core.security import get_current_user
from ..models.models import User, Quiz, Resume
from ..schemas.schemas import (
    QuizGenerateRequest,
    QuizResponse,
    QuizSubmitRequest,
    QuizSubmitResponse
)
from ..services.gemini_service import GeminiService
from ..utils.helpers import calculate_quiz_score

router = APIRouter(prefix="/api/quiz", tags=["Quiz"])


@router.post("/generate", response_model=QuizResponse)
def generate_quiz(
    request: QuizGenerateRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate a quiz on a specific topic."""
    
    # Verify user exists
    user = db.query(User).filter(User.id == current_user["user_id"]).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Generate questions using Gemini
    questions = GeminiService.generate_quiz_questions(
        topic=request.topic,
        num_questions=request.num_questions,
        difficulty=request.difficulty
    )
    
    if not questions:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate quiz questions"
        )
    
    # Create quiz record
    quiz = Quiz(
        user_id=current_user["user_id"],
        title=f"{request.topic} - {request.difficulty.capitalize()} Quiz",
        topic=request.topic,
        questions=questions,
    )
    
    db.add(quiz)
    db.commit()
    db.refresh(quiz)
    
    return quiz


@router.get("/list", response_model=list[QuizResponse])
def list_quizzes(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all quizzes for the current user."""
    
    quizzes = db.query(Quiz).filter(
        Quiz.user_id == current_user["user_id"]
    ).order_by(Quiz.created_at.desc()).all()
    
    return quizzes


@router.get("/{quiz_id}", response_model=QuizResponse)
def get_quiz(
    quiz_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific quiz."""
    
    quiz = db.query(Quiz).filter(
        Quiz.id == quiz_id,
        Quiz.user_id == current_user["user_id"]
    ).first()
    
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    
    return quiz


@router.post("/{quiz_id}/submit", response_model=QuizSubmitResponse)
def submit_quiz(
    quiz_id: int,
    request: QuizSubmitRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Submit quiz answers and get score."""
    
    quiz = db.query(Quiz).filter(
        Quiz.id == quiz_id,
        Quiz.user_id == current_user["user_id"]
    ).first()
    
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    
    # Build correct answers mapping
    correct_answers = {}
    for question in quiz.questions:
        correct_answers[question["id"]] = question["correct_answer"]
    
    # Calculate score
    score, correct_count = calculate_quiz_score(
        request.user_answers,
        correct_answers
    )
    
    # Prepare feedback
    feedback = []
    for question in quiz.questions:
        q_id = question["id"]
        user_answer = request.user_answers.get(q_id)
        correct_answer = question["correct_answer"]
        
        feedback.append({
            "question_id": q_id,
            "question": question["question"],
            "user_answer": user_answer,
            "correct_answer": correct_answer,
            "is_correct": user_answer == correct_answer,
            "explanation": question.get("explanation", "")
        })
    
    # Update quiz record
    quiz.user_answers = request.user_answers
    quiz.score = score
    quiz.is_completed = True
    db.commit()
    
    return QuizSubmitResponse(
        quiz_id=quiz_id,
        score=score,
        total_questions=len(correct_answers),
        correct_answers=correct_count,
        feedback=feedback
    )


@router.delete("/{quiz_id}")
def delete_quiz(
    quiz_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a quiz."""
    
    quiz = db.query(Quiz).filter(
        Quiz.id == quiz_id,
        Quiz.user_id == current_user["user_id"]
    ).first()
    
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    
    db.delete(quiz)
    db.commit()
    
    return {"message": "Quiz deleted successfully"}
