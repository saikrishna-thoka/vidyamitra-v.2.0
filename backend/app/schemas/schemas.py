"""
Pydantic request/response schemas.
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime


# ==================== Auth Schemas ====================
class UserRegisterRequest(BaseModel):
    """User registration request."""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    full_name: Optional[str] = None
    password: str = Field(..., min_length=8)


class UserLoginRequest(BaseModel):
    """User login request."""
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """Token response."""
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    """User response."""
    id: int
    email: str
    username: str
    full_name: Optional[str] = None
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Resume Schemas ====================
class ResumeUploadRequest(BaseModel):
    """Resume upload request."""
    filename: str


class ResumeAnalysis(BaseModel):
    """Resume analysis result."""
    strengths: List[str]
    skill_gaps: List[str]
    recommended_roles: List[str]
    learning_plan: List[dict]


class ResumeResponse(BaseModel):
    """Resume response."""
    id: int
    user_id: int
    filename: str
    analysis: Optional[dict] = None
    strengths: Optional[List[str]] = None
    skill_gaps: Optional[List[str]] = None
    recommended_roles: Optional[List[str]] = None
    learning_plan: Optional[List[dict]] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Quiz Schemas ====================
class QuestionOption(BaseModel):
    """Quiz question option."""
    id: str
    text: str


class QuizQuestion(BaseModel):
    """Quiz question."""
    id: str
    question: str
    options: List[QuestionOption]
    correct_answer: str


class QuizGenerateRequest(BaseModel):
    """Quiz generation request."""
    topic: str
    num_questions: int = Field(default=5, ge=1, le=20)
    difficulty: str = Field(default="medium", pattern="^(easy|medium|hard)$")


class QuizResponse(BaseModel):
    """Quiz response."""
    id: int
    user_id: int
    title: str
    topic: str
    questions: List[dict]
    score: Optional[float] = None
    is_completed: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class QuizSubmitRequest(BaseModel):
    """Quiz submission request."""
    user_answers: dict


class QuizSubmitResponse(BaseModel):
    """Quiz submission response."""
    quiz_id: int
    score: float
    total_questions: int
    correct_answers: int
    feedback: List[dict]


# ==================== Interview Schemas ====================
class InterviewStartRequest(BaseModel):
    """Start mock interview request."""
    position: str
    interview_type: str = Field(default="technical", pattern="^(technical|hr|behavioral)$")


class InterviewQuestionResponse(BaseModel):
    """Interview question response."""
    question_id: str
    question: str


class InterviewAnswerRequest(BaseModel):
    """Interview answer submission."""
    question_id: str
    answer: str


class InterviewResponse(BaseModel):
    """Interview response."""
    id: int
    user_id: int
    position: str
    interview_type: str
    questions_and_answers: List[dict]
    feedback: Optional[dict] = None
    score: Optional[float] = None
    is_completed: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Progress Schemas ====================
class ProgressResponse(BaseModel):
    """Progress response."""
    id: int
    user_id: int
    quizzes_completed: int
    interviews_completed: int
    average_quiz_score: float
    average_interview_score: float
    skills_improved: Optional[List[str]] = None
    learning_goals: Optional[List[str]] = None
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Skill Gap Evaluation Schemas ====================
class SkillGapRequest(BaseModel):
    """Skill gap evaluation request."""
    target_role: str


class SkillGapResponse(BaseModel):
    """Skill gap evaluation response."""
    target_role: str
    current_skills: List[str]
    required_skills: List[str]
    skill_gaps: List[str]
    priority_skills: List[str]
    estimated_time_to_improve: dict


# ==================== Learning Plan Schemas ====================
class LearningPlanRequest(BaseModel):
    """Learning plan request."""
    resume_id: int
    target_role: str


class LearningPlanResponse(BaseModel):
    """Learning plan response."""
    resume_id: int
    target_role: str
    week_1: Optional[dict] = None
    week_2: Optional[dict] = None
    week_3: Optional[dict] = None
    week_4: Optional[dict] = None
    resources: List[dict] = Field(default_factory=list)


# ==================== Error Schemas ====================
class ErrorResponse(BaseModel):
    """Error response."""
    detail: str
    status_code: int
