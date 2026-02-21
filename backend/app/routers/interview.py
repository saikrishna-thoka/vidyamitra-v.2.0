"""
Interview router for mock interview sessions.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..core.security import get_current_user
from ..models.models import User, Interview
from ..schemas.schemas import (
    InterviewStartRequest,
    InterviewQuestionResponse,
    InterviewAnswerRequest,
    InterviewResponse
)
from ..services.gemini_service import GeminiService
from ..utils.helpers import calculate_interview_score

router = APIRouter(prefix="/api/interview", tags=["Interview"])

# In-memory store for interview sessions (in production, use database)
interview_sessions = {}


@router.post("/start", response_model=InterviewResponse)
def start_interview(
    request: InterviewStartRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Start a new mock interview."""
    
    # Verify user exists
    user = db.query(User).filter(User.id == current_user["user_id"]).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Generate interview questions
    questions = GeminiService.generate_interview_questions(
        position=request.position,
        interview_type=request.interview_type,
        num_questions=5
    )
    
    if not questions:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate interview questions"
        )
    
    # Create interview record
    interview = Interview(
        user_id=current_user["user_id"],
        position=request.position,
        interview_type=request.interview_type,
        questions_and_answers=[]
    )
    
    db.add(interview)
    db.commit()
    db.refresh(interview)
    
    # Store questions in session
    interview_sessions[interview.id] = {
        "questions": questions,
        "current_index": 0,
        "answers": []
    }
    
    return interview


@router.get("/{interview_id}/next-question", response_model=InterviewQuestionResponse)
def get_next_question(
    interview_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get the next interview question."""
    
    interview = db.query(Interview).filter(
        Interview.id == interview_id,
        Interview.user_id == current_user["user_id"]
    ).first()
    
    if not interview:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Interview not found"
        )
    
    if interview.is_completed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Interview is already completed"
        )
    
    session = interview_sessions.get(interview_id)
    if not session:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Interview session not found"
        )
    
    current_index = session["current_index"]
    questions = session["questions"]
    
    if current_index >= len(questions):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="All questions completed. Call /submit endpoint."
        )
    
    current_question = questions[current_index]
    
    return InterviewQuestionResponse(
        question_id=current_question["id"],
        question=current_question["question"]
    )


@router.post("/{interview_id}/answer")
def submit_answer(
    interview_id: int,
    request: InterviewAnswerRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Submit an answer to an interview question."""
    
    interview = db.query(Interview).filter(
        Interview.id == interview_id,
        Interview.user_id == current_user["user_id"]
    ).first()
    
    if not interview:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Interview not found"
        )
    
    session = interview_sessions.get(interview_id)
    if not session:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Interview session not found"
        )
    
    current_index = session["current_index"]
    questions = session["questions"]
    current_question = questions[current_index]
    
    # Evaluate answer
    evaluation = GeminiService.evaluate_answer(
        question=current_question["question"],
        user_answer=request.answer,
        sample_answer=current_question.get("sample_answer", "")
    )
    
    # Store answer with evaluation
    session["answers"].append({
        "question_id": request.question_id,
        "question": current_question["question"],
        "user_answer": request.answer,
        "evaluation": evaluation
    })
    
    # Move to next question
    session["current_index"] += 1
    
    return {
        "message": "Answer submitted",
        "evaluation": evaluation,
        "questions_remaining": len(questions) - session["current_index"]
    }


@router.post("/{interview_id}/submit", response_model=InterviewResponse)
def submit_interview(
    interview_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Submit interview and calculate final score."""
    
    interview = db.query(Interview).filter(
        Interview.id == interview_id,
        Interview.user_id == current_user["user_id"]
    ).first()
    
    if not interview:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Interview not found"
        )
    
    session = interview_sessions.get(interview_id)
    if not session:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Interview session not found"
        )
    
    answers = session["answers"]
    
    if not answers:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No answers to submit"
        )
    
    # Calculate score
    evaluations = [ans["evaluation"] for ans in answers]
    score = calculate_interview_score(evaluations)
    
    # Update interview
    interview.questions_and_answers = answers
    interview.score = score
    interview.is_completed = True
    interview.feedback = {
        "average_score": score,
        "evaluations_count": len(evaluations)
    }
    
    db.commit()
    db.refresh(interview)
    
    # Clean up session
    del interview_sessions[interview_id]
    
    return interview


@router.get("/list", response_model=list[InterviewResponse])
def list_interviews(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all interviews for the current user."""
    
    interviews = db.query(Interview).filter(
        Interview.user_id == current_user["user_id"]
    ).order_by(Interview.created_at.desc()).all()
    
    return interviews


@router.get("/{interview_id}", response_model=InterviewResponse)
def get_interview(
    interview_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific interview."""
    
    interview = db.query(Interview).filter(
        Interview.id == interview_id,
        Interview.user_id == current_user["user_id"]
    ).first()
    
    if not interview:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Interview not found"
        )
    
    return interview
