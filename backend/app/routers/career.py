"""
Skill Gap router for evaluating skill gaps and generating learning plans.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..core.security import get_current_user
from ..models.models import Resume
from ..schemas.schemas import SkillGapRequest, SkillGapResponse, LearningPlanRequest, LearningPlanResponse
from ..services.gemini_service import GeminiService
from ..utils.helpers import format_learning_plan_response

router = APIRouter(prefix="/api/career", tags=["Career"])


@router.post("/skill-gap", response_model=SkillGapResponse)
def evaluate_skill_gap(
    request: SkillGapRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Evaluate skill gap for a target role."""
    
    # Get user's resumes to extract skills
    resumes = db.query(Resume).filter(
        Resume.user_id == current_user["user_id"]
    ).all()
    
    if not resumes:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No resume found. Please upload a resume first."
        )
    
    # Collect all skills from resumes
    all_skills = set()
    for resume in resumes:
        if resume.strengths:
            all_skills.update(resume.strengths)
    
    current_skills = list(all_skills) if all_skills else ["General knowledge"]
    
    # Get skill gap analysis
    analysis = GeminiService.evaluate_skill_gap(
        current_skills=current_skills,
        target_role=request.target_role
    )
    
    return SkillGapResponse(
        target_role=request.target_role,
        current_skills=analysis.get("current_skills", current_skills),
        required_skills=analysis.get("required_skills", []),
        skill_gaps=analysis.get("skill_gaps", []),
        priority_skills=analysis.get("priority_skills", []),
        estimated_time_to_improve={
            "months": analysis.get("estimated_months", 6),
            "weeks": analysis.get("estimated_months", 6) * 4
        }
    )


@router.post("/learning-plan", response_model=LearningPlanResponse)
def generate_learning_plan(
    request: LearningPlanRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate a personalized learning plan."""
    
    # Verify resume belongs to user
    resume = db.query(Resume).filter(
        Resume.id == request.resume_id,
        Resume.user_id == current_user["user_id"]
    ).first()
    
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )
    
    # Get current skills from resume
    current_skills = resume.strengths or ["General knowledge"]
    
    # Generate learning plan
    plan = GeminiService.generate_learning_plan(
        current_skills=current_skills,
        target_role=request.target_role,
        timeframe_weeks=12
    )
    
    formatted_plan = format_learning_plan_response(plan)
    
    return LearningPlanResponse(
        resume_id=request.resume_id,
        target_role=request.target_role,
        **formatted_plan,
        resources=[]
    )
