"""
Google Gemini AI service for resume analysis and content generation.
"""
import json
import logging
import google.generativeai as genai
from typing import Dict, List, Any
from ..core.config import settings

logger = logging.getLogger(__name__)

# Configure Gemini
genai.configure(api_key=settings.GEMINI_API_KEY)


class GeminiService:
    """Service for interacting with Google Gemini API."""
    
    MODEL_NAME = "gemini-pro"
    
    @staticmethod
    def analyze_resume(resume_text: str) -> Dict[str, Any]:
        """
        Analyze resume text using Gemini API.
        
        Args:
            resume_text: The resume content as text
            
        Returns:
            Dictionary with analysis results including strengths, skill gaps, etc.
        """
        try:
            model = genai.GenerativeModel(GeminiService.MODEL_NAME)
            
            prompt = f"""Analyze the following resume and provide detailed career guidance in JSON format.

Resume:
{resume_text}

Please provide a JSON response with the following structure:
{{
    "strengths": ["List of identified strengths and achievements"],
    "skill_gaps": ["Skills that are missing or need improvement"],
    "recommended_roles": ["Top 3-5 suitable job positions based on skills"],
    "learning_plan": [
        {{
            "skill": "Skill name",
            "priority": "High/Medium/Low",
            "resources": ["Recommended resources"],
            "estimated_weeks": 2-8
        }}
    ],
    "career_summary": "Brief career assessment"
}}

Return ONLY valid JSON, no additional text."""

            response = model.generate_content(prompt)
            
            # Extract and parse JSON from response
            response_text = response.text.strip()
            
            # Try to find JSON in the response
            if "```json" in response_text:
                json_start = response_text.find("```json") + 7
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            elif "```" in response_text:
                json_start = response_text.find("```") + 3
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            
            analysis = json.loads(response_text)
            return analysis
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON parsing error: {e}")
            return {
                "strengths": [],
                "skill_gaps": [],
                "recommended_roles": [],
                "learning_plan": [],
                "career_summary": "Error parsing response"
            }
        except Exception as e:
            logger.error(f"Gemini API error: {e}")
            return {
                "strengths": [],
                "skill_gaps": [],
                "recommended_roles": [],
                "learning_plan": [],
                "career_summary": f"Error: {str(e)}"
            }
    
    @staticmethod
    def evaluate_skill_gap(
        current_skills: List[str],
        target_role: str,
        experience: str = ""
    ) -> Dict[str, Any]:
        """
        Evaluate skill gap for a target role.
        
        Args:
            current_skills: List of current skills
            target_role: Target job position
            experience: Years/description of experience
            
        Returns:
            Skill gap analysis
        """
        try:
            model = genai.GenerativeModel(GeminiService.MODEL_NAME)
            
            skills_str = ", ".join(current_skills)
            prompt = f"""Evaluate skill gaps for the following:

Current Skills: {skills_str}
Target Role: {target_role}
Experience: {experience}

Provide a JSON response with this structure:
{{
    "current_skills": {json.dumps(current_skills)},
    "required_skills": ["Skills needed for the target role"],
    "skill_gaps": ["Skills to acquire"],
    "priority_skills": ["Top 3 skills to focus on"],
    "estimated_months": 3-12,
    "learning_resources": [
        {{
            "skill": "Skill",
            "resource_type": "Course/Book/Project",
            "name": "Resource name"
        }}
    ]
}}

Return ONLY valid JSON."""

            response = model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Extract JSON if wrapped
            if "```json" in response_text:
                json_start = response_text.find("```json") + 7
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            elif "```" in response_text:
                json_start = response_text.find("```") + 3
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            
            analysis = json.loads(response_text)
            return analysis
            
        except Exception as e:
            logger.error(f"Skill gap evaluation error: {e}")
            return {
                "current_skills": current_skills,
                "required_skills": [],
                "skill_gaps": [],
                "priority_skills": [],
                "estimated_months": 6,
                "learning_resources": []
            }
    
    @staticmethod
    def generate_quiz_questions(
        topic: str,
        num_questions: int = 5,
        difficulty: str = "medium"
    ) -> List[Dict[str, Any]]:
        """
        Generate quiz questions for a specific topic.
        
        Args:
            topic: Quiz topic/subject
            num_questions: Number of questions to generate
            difficulty: Difficulty level (easy, medium, hard)
            
        Returns:
            List of quiz questions
        """
        try:
            model = genai.GenerativeModel(GeminiService.MODEL_NAME)
            
            prompt = f"""Generate {num_questions} multiple-choice questions about {topic} at {difficulty} difficulty level.

Format the response as a JSON array with this structure:
[
    {{
        "id": "q1",
        "question": "Question text?",
        "options": [
            {{"id": "a", "text": "Option A"}},
            {{"id": "b", "text": "Option B"}},
            {{"id": "c", "text": "Option C"}},
            {{"id": "d", "text": "Option D"}}
        ],
        "correct_answer": "a",
        "explanation": "Why this is correct"
    }}
]

Return ONLY valid JSON array."""

            response = model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Extract JSON if wrapped
            if "```json" in response_text:
                json_start = response_text.find("```json") + 7
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            elif "```" in response_text:
                json_start = response_text.find("```") + 3
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            
            questions = json.loads(response_text)
            return questions
            
        except Exception as e:
            logger.error(f"Quiz generation error: {e}")
            return []
    
    @staticmethod
    def generate_interview_questions(
        position: str,
        interview_type: str = "technical",
        num_questions: int = 5
    ) -> List[Dict[str, str]]:
        """
        Generate mock interview questions.
        
        Args:
            position: Target job position
            interview_type: Type of interview (technical, hr, behavioral)
            num_questions: Number of questions
            
        Returns:
            List of interview questions
        """
        try:
            model = genai.GenerativeModel(GeminiService.MODEL_NAME)
            
            prompt = f"""Generate {num_questions} {interview_type} interview questions for a {position} position.

Format as JSON array:
[
    {{
        "id": "q1",
        "question": "Question text?",
        "sample_answer": "A good answer would include...",
        "evaluation_criteria": ["Point 1", "Point 2"]
    }}
]

Return ONLY valid JSON array."""

            response = model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Extract JSON
            if "```json" in response_text:
                json_start = response_text.find("```json") + 7
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            elif "```" in response_text:
                json_start = response_text.find("```") + 3
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            
            questions = json.loads(response_text)
            return questions
            
        except Exception as e:
            logger.error(f"Interview question generation error: {e}")
            return []
    
    @staticmethod
    def evaluate_answer(
        question: str,
        user_answer: str,
        sample_answer: str
    ) -> Dict[str, Any]:
        """
        Evaluate a user's answer to an interview question.
        
        Args:
            question: The interview question
            user_answer: User's response
            sample_answer: Sample/expected answer
            
        Returns:
            Evaluation with score and feedback
        """
        try:
            model = genai.GenerativeModel(GeminiService.MODEL_NAME)
            
            prompt = f"""Evaluate the following interview answer:

Question: {question}

User's Answer: {user_answer}

Sample/Expected Answer: {sample_answer}

Provide evaluation as JSON:
{{
    "score": 1-10,
    "strengths": ["What was good"],
    "improvements": ["Areas to improve"],
    "feedback": "Constructive feedback"
}}

Return ONLY valid JSON."""

            response = model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Extract JSON
            if "```json" in response_text:
                json_start = response_text.find("```json") + 7
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            elif "```" in response_text:
                json_start = response_text.find("```") + 3
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            
            evaluation = json.loads(response_text)
            return evaluation
            
        except Exception as e:
            logger.error(f"Answer evaluation error: {e}")
            return {
                "score": 5,
                "strengths": [],
                "improvements": [],
                "feedback": f"Error evaluating answer: {str(e)}"
            }
    
    @staticmethod
    def generate_learning_plan(
        current_skills: List[str],
        target_role: str,
        timeframe_weeks: int = 12
    ) -> List[Dict[str, Any]]:
        """
        Generate a structured learning plan.
        
        Args:
            current_skills: User's current skills
            target_role: Target position
            timeframe_weeks: Number of weeks for the plan
            
        Returns:
            Weekly learning plan
        """
        try:
            model = genai.GenerativeModel(GeminiService.MODEL_NAME)
            
            skills_str = ", ".join(current_skills)
            weeks = min(max(timeframe_weeks, 4), 16)
            
            prompt = f"""Create a {weeks}-week learning plan to transition from current skills to {target_role} role.

Current Skills: {skills_str}
Target Role: {target_role}

Format as JSON array (one per week):
[
    {{
        "week": 1,
        "focus_area": "Topic to focus on",
        "topics": ["Topic 1", "Topic 2"],
        "activities": ["Activity 1", "Activity 2"],
        "learning_resources": [
            {{
                "type": "Course/Book/Project",
                "name": "Resource name",
                "url": "link if applicable",
                "time_hours": 10-15
            }}
        ],
        "milestone": "What to achieve by end of week"
    }}
]

Return ONLY valid JSON array."""

            response = model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Extract JSON
            if "```json" in response_text:
                json_start = response_text.find("```json") + 7
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            elif "```" in response_text:
                json_start = response_text.find("```") + 3
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            
            plan = json.loads(response_text)
            return plan[:weeks]  # Ensure we only return requested weeks
            
        except Exception as e:
            logger.error(f"Learning plan generation error: {e}")
            return []
