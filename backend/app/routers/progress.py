"""
Progress tracking router for monitoring user progress.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..core.database import get_db
from ..core.security import get_current_user
from ..models.models import User, Progress, Quiz, Interview, Resume
from ..schemas.schemas import ProgressResponse

router = APIRouter(prefix="/api/progress", tags=["Progress"])


@router.get("/me", response_model=ProgressResponse)
def get_user_progress(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get current user's progress."""
    
    user_id = current_user["user_id"]
    
    # Get or create progress record
    progress = db.query(Progress).filter(
        Progress.user_id == user_id
    ).first()
    
    if not progress:
        progress = Progress(user_id=user_id)
        db.add(progress)
        db.commit()
    
    # Calculate stats
    completed_quizzes = db.query(Quiz).filter(
        Quiz.user_id == user_id,
        Quiz.is_completed == True
    ).all()
    
    completed_interviews = db.query(Interview).filter(
        Interview.user_id == user_id,
        Interview.is_completed == True
    ).all()
    
    # Calculate average scores
    avg_quiz_score = 0.0
    if completed_quizzes:
        avg_quiz_score = sum(q.score for q in completed_quizzes) / len(completed_quizzes)
    
    avg_interview_score = 0.0
    if completed_interviews:
        avg_interview_score = sum(i.score for i in completed_interviews) / len(completed_interviews)
    
    # Update progress record
    progress.quizzes_completed = len(completed_quizzes)
    progress.interviews_completed = len(completed_interviews)
    progress.average_quiz_score = avg_quiz_score
    progress.average_interview_score = avg_interview_score
    
    db.commit()
    db.refresh(progress)
    
    return progress


@router.get("/dashboard")
def get_dashboard_stats(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get comprehensive dashboard statistics."""
    
    user_id = current_user["user_id"]
    
    # Get counts
    resumes_count = db.query(func.count(Resume.id)).filter(
        Resume.user_id == user_id
    ).scalar() or 0
    
    total_quizzes = db.query(func.count(Quiz.id)).filter(
        Quiz.user_id == user_id
    ).scalar() or 0
    
    completed_quizzes = db.query(func.count(Quiz.id)).filter(
        Quiz.user_id == user_id,
        Quiz.is_completed == True
    ).scalar() or 0
    
    total_interviews = db.query(func.count(Interview.id)).filter(
        Interview.user_id == user_id
    ).scalar() or 0
    
    completed_interviews = db.query(func.count(Interview.id)).filter(
        Interview.user_id == user_id,
        Interview.is_completed == True
    ).scalar() or 0
    
    # Get average scores
    quiz_scores = db.query(Quiz.score).filter(
        Quiz.user_id == user_id,
        Quiz.is_completed == True,
        Quiz.score.isnot(None)
    ).all()
    
    avg_quiz_score = sum(s[0] for s in quiz_scores) / len(quiz_scores) if quiz_scores else 0.0
    
    interview_scores = db.query(Interview.score).filter(
        Interview.user_id == user_id,
        Interview.is_completed == True,
        Interview.score.isnot(None)
    ).all()
    
    avg_interview_score = sum(s[0] for s in interview_scores) / len(interview_scores) if interview_scores else 0.0
    
    return {
        "resumes_uploaded": resumes_count,
        "quizzes": {
            "total": total_quizzes,
            "completed": completed_quizzes,
            "average_score": round(avg_quiz_score, 2)
        },
        "interviews": {
            "total": total_interviews,
            "completed": completed_interviews,
            "average_score": round(avg_interview_score, 2)
        },
        "learning_progress": {
            "quiz_completion_rate": round(
                (completed_quizzes / total_quizzes * 100) if total_quizzes > 0 else 0, 2
            ),
            "interview_completion_rate": round(
                (completed_interviews / total_interviews * 100) if total_interviews > 0 else 0, 2
            )
        }
    }
