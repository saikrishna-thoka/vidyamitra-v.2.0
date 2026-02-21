"""
Utility functions for the application.
"""
import PyPDF2
import io
import re
from typing import Optional
import logging

logger = logging.getLogger(__name__)


def extract_text_from_pdf(pdf_content: bytes) -> str:
    """
    Extract text from PDF file.
    
    Args:
        pdf_content: PDF file content as bytes
        
    Returns:
        Extracted text from PDF
    """
    try:
        pdf_file = io.BytesIO(pdf_content)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        
        return text.strip()
    except Exception as e:
        logger.error(f"PDF extraction error: {e}")
        return ""


def validate_email(email: str) -> bool:
    """
    Validate email format.
    
    Args:
        email: Email address to validate
        
    Returns:
        True if valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def calculate_quiz_score(
    user_answers: dict,
    correct_answers: dict
) -> tuple[float, int]:
    """
    Calculate quiz score and number of correct answers.
    
    Args:
        user_answers: User's answers dictionary
        correct_answers: Dictionary with correct answers
        
    Returns:
        Tuple of (score as percentage, number of correct answers)
    """
    if not correct_answers:
        return 0.0, 0
    
    correct_count = 0
    for question_id, user_answer in user_answers.items():
        if question_id in correct_answers:
            if user_answer == correct_answers[question_id]:
                correct_count += 1
    
    total = len(correct_answers)
    score = (correct_count / total * 100) if total > 0 else 0.0
    
    return score, correct_count


def calculate_interview_score(
    answers_evaluations: list[dict]
) -> float:
    """
    Calculate overall interview score from answer evaluations.
    
    Args:
        answers_evaluations: List of evaluation dictionaries with scores
        
    Returns:
        Average score as percentage
    """
    if not answers_evaluations:
        return 0.0
    
    total_score = sum(
        eval.get("score", 5) * 10 
        for eval in answers_evaluations
    )
    average = total_score / len(answers_evaluations)
    
    return min(average, 100.0)  # Cap at 100


def format_learning_plan_response(plan: list[dict]) -> dict:
    """
    Format learning plan into a structured response.
    
    Args:
        plan: Learning plan from Gemini
        
    Returns:
        Formatted response
    """
    result = {
        "week_1": None,
        "week_2": None,
        "week_3": None,
        "week_4": None,
    }
    
    for item in plan:
        week = item.get("week", 1)
        if week not in (1, 2, 3, 4):
            continue
        result[f"week_{week}"] = {
            "focus_area": item.get("focus_area", ""),
            "topics": item.get("topics", []),
            "activities": item.get("activities", []),
            "learning_resources": item.get("learning_resources", []),
            "milestone": item.get("milestone", "")
        }
    
    return result
