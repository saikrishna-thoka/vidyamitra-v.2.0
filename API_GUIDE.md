# VidyāMitra - Complete API Documentation

## Base URL
```
http://localhost:8000/api
```

## Authentication
All endpoints except `/auth/register` and `/auth/login` require a JWT token in the Authorization header:
```
Authorization: Bearer <your_token_here>
```

---

## Authentication Endpoints

### 1. Register User
**POST** `/auth/register`

**Request Body:**
```json
{
  "email": "user@example.com",
  "username": "username123",
  "full_name": "John Doe",
  "password": "SecurePassword123"
}
```

**Response:** (200 OK)
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "username123",
  "full_name": "John Doe",
  "is_active": true,
  "created_at": "2024-01-15T10:00:00"
}
```

**Error Responses:**
- 400: User already exists
- 422: Validation error

---

### 2. Login
**POST** `/auth/login`

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123"
}
```

**Response:** (200 OK)
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error Responses:**
- 401: Invalid email or password
- 403: User account is inactive

---

### 3. Get Current User
**GET** `/auth/me`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "username123",
  "full_name": "John Doe",
  "is_active": true,
  "created_at": "2024-01-15T10:00:00"
}
```

**Error Responses:**
- 401: Invalid or missing token
- 404: User not found

---

## Resume Endpoints

### 1. Upload Resume
**POST** `/resume/upload`

**Headers:** 
- `Authorization: Bearer <token>`
- `Content-Type: multipart/form-data`

**Form Data:**
- `file`: Resume file (PDF or TXT)

**Response:** (200 OK)
```json
{
  "id": 1,
  "user_id": 1,
  "filename": "resume.pdf",
  "analysis": {
    "strengths": ["Python", "FastAPI", "Problem Solving"],
    "skill_gaps": ["Kubernetes", "Rust"],
    "recommended_roles": ["Senior Developer", "Tech Lead"],
    "learning_plan": [
      {
        "skill": "Kubernetes",
        "priority": "High",
        "estimated_weeks": 4
      }
    ]
  },
  "strengths": ["Python", "FastAPI"],
  "skill_gaps": ["Kubernetes"],
  "recommended_roles": ["Senior Developer"],
  "learning_plan": [],
  "created_at": "2024-01-15T10:05:00"
}
```

**Error Responses:**
- 400: Invalid file format
- 404: User not found
- 500: Analysis failed

---

### 2. List Resumes
**GET** `/resume/list`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
[
  {
    "id": 1,
    "user_id": 1,
    "filename": "resume.pdf",
    "strengths": ["Python", "FastAPI"],
    "skill_gaps": ["Kubernetes"],
    "recommended_roles": ["Senior Developer"],
    "created_at": "2024-01-15T10:05:00"
  }
]
```

---

### 3. Get Resume by ID
**GET** `/resume/{resume_id}`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "id": 1,
  "user_id": 1,
  "filename": "resume.pdf",
  "analysis": {...},
  "created_at": "2024-01-15T10:05:00"
}
```

**Error Responses:**
- 404: Resume not found

---

### 4. Delete Resume
**DELETE** `/resume/{resume_id}`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "message": "Resume deleted successfully"
}
```

---

## Career Guidance Endpoints

### 1. Evaluate Skill Gap
**POST** `/career/skill-gap`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "target_role": "Senior Full-Stack Engineer"
}
```

**Response:** (200 OK)
```json
{
  "target_role": "Senior Full-Stack Engineer",
  "current_skills": ["Python", "JavaScript", "React"],
  "required_skills": ["Python", "JavaScript", "React", "DevOps", "AWS"],
  "skill_gaps": ["DevOps", "AWS"],
  "priority_skills": ["AWS", "Docker", "Kubernetes"],
  "estimated_time_to_improve": {
    "months": 6,
    "weeks": 24
  }
}
```

**Error Responses:**
- 404: No resume found

---

### 2. Generate Learning Plan
**POST** `/career/learning-plan`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "resume_id": 1,
  "target_role": "Cloud Architect"
}
```

**Response:** (200 OK)
```json
{
  "resume_id": 1,
  "target_role": "Cloud Architect",
  "week_1": {
    "focus_area": "Cloud Fundamentals",
    "topics": ["Cloud Concepts", "AWS Basics"],
    "activities": ["AWS Free Tier Setup", "Read AWS Documentation"],
    "learning_resources": [
      {
        "type": "Course",
        "name": "AWS Fundamentals",
        "url": "https://...",
        "time_hours": 12
      }
    ],
    "milestone": "Complete AWS Fundamentals Course"
  },
  "week_2": {...},
  "resources": []
}
```

---

## Quiz Endpoints

### 1. Generate Quiz
**POST** `/quiz/generate`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "topic": "Python",
  "num_questions": 5,
  "difficulty": "medium"
}
```

**Parameters:**
- `topic`: String (required)
- `num_questions`: Integer 1-20 (default: 5)
- `difficulty`: "easy", "medium", or "hard" (default: "medium")

**Response:** (200 OK)
```json
{
  "id": 1,
  "user_id": 1,
  "title": "Python - Medium Quiz",
  "topic": "Python",
  "questions": [
    {
      "id": "q1",
      "question": "What is Python?",
      "options": [
        {"id": "a", "text": "A programming language"},
        {"id": "b", "text": "A snake"},
        {"id": "c", "text": "A snake species"},
        {"id": "d", "text": "All of the above"}
      ],
      "correct_answer": "a",
      "explanation": "Python is a programming language."
    }
  ],
  "score": null,
  "is_completed": false,
  "created_at": "2024-01-15T10:10:00"
}
```

---

### 2. List Quizzes
**GET** `/quiz/list`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
[
  {
    "id": 1,
    "user_id": 1,
    "title": "Python - Medium Quiz",
    "topic": "Python",
    "score": null,
    "is_completed": false,
    "created_at": "2024-01-15T10:10:00"
  }
]
```

---

### 3. Get Quiz by ID
**GET** `/quiz/{quiz_id}`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "id": 1,
  "user_id": 1,
  "title": "Python - Medium Quiz",
  "questions": [...],
  "score": null,
  "is_completed": false,
  "created_at": "2024-01-15T10:10:00"
}
```

---

### 4. Submit Quiz
**POST** `/quiz/{quiz_id}/submit`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "user_answers": {
    "q1": "a",
    "q2": "b",
    "q3": "c"
  }
}
```

**Response:** (200 OK)
```json
{
  "quiz_id": 1,
  "score": 80.0,
  "total_questions": 5,
  "correct_answers": 4,
  "feedback": [
    {
      "question_id": "q1",
      "question": "What is Python?",
      "user_answer": "a",
      "correct_answer": "a",
      "is_correct": true,
      "explanation": "Correct! Python is a programming language."
    }
  ]
}
```

---

### 5. Delete Quiz
**DELETE** `/quiz/{quiz_id}`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "message": "Quiz deleted successfully"
}
```

---

## Interview Endpoints

### 1. Start Mock Interview
**POST** `/interview/start`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "position": "Senior Developer",
  "interview_type": "technical"
}
```

**Parameters:**
- `position`: String (required)
- `interview_type`: "technical", "hr", or "behavioral" (default: "technical")

**Response:** (200 OK)
```json
{
  "id": 1,
  "user_id": 1,
  "position": "Senior Developer",
  "interview_type": "technical",
  "questions_and_answers": [],
  "feedback": null,
  "score": null,
  "is_completed": false,
  "created_at": "2024-01-15T10:15:00"
}
```

---

### 2. Get Next Question
**GET** `/interview/{interview_id}/next-question`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "question_id": "q1",
  "question": "Explain the difference between var, let, and const in JavaScript."
}
```

**Error Responses:**
- 400: All questions completed
- 404: Interview not found

---

### 3. Submit Answer
**POST** `/interview/{interview_id}/answer`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "question_id": "q1",
  "answer": "Var is function scoped, let and const are block scoped..."
}
```

**Response:** (200 OK)
```json
{
  "message": "Answer submitted",
  "evaluation": {
    "score": 8,
    "strengths": ["Good technical understanding"],
    "improvements": ["Could provide more examples"],
    "feedback": "Good answer, well explained."
  },
  "questions_remaining": 4
}
```

---

### 4. Submit Interview
**POST** `/interview/{interview_id}/submit`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "id": 1,
  "user_id": 1,
  "position": "Senior Developer",
  "interview_type": "technical",
  "questions_and_answers": [...],
  "feedback": {
    "average_score": 76.5,
    "evaluations_count": 5
  },
  "score": 76.5,
  "is_completed": true,
  "created_at": "2024-01-15T10:15:00"
}
```

---

### 5. List Interviews
**GET** `/interview/list`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
[
  {
    "id": 1,
    "user_id": 1,
    "position": "Senior Developer",
    "interview_type": "technical",
    "score": 76.5,
    "is_completed": true,
    "created_at": "2024-01-15T10:15:00"
  }
]
```

---

### 6. Get Interview Details
**GET** `/interview/{interview_id}`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "id": 1,
  "user_id": 1,
  "position": "Senior Developer",
  "interview_type": "technical",
  "questions_and_answers": [
    {
      "question": "...",
      "user_answer": "...",
      "evaluation": {...}
    }
  ],
  "score": 76.5,
  "is_completed": true
}
```

---

## Progress Tracking Endpoints

### 1. Get User Progress
**GET** `/progress/me`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "id": 1,
  "user_id": 1,
  "quizzes_completed": 3,
  "interviews_completed": 2,
  "average_quiz_score": 82.5,
  "average_interview_score": 76.0,
  "skills_improved": ["Python", "System Design"],
  "learning_goals": ["Master DevOps", "Learn Kubernetes"],
  "updated_at": "2024-01-15T10:20:00"
}
```

---

### 2. Get Dashboard Statistics
**GET** `/progress/dashboard`

**Headers:** `Authorization: Bearer <token>`

**Response:** (200 OK)
```json
{
  "resumes_uploaded": 1,
  "quizzes": {
    "total": 5,
    "completed": 3,
    "average_score": 82.5
  },
  "interviews": {
    "total": 3,
    "completed": 2,
    "average_score": 76.0
  },
  "learning_progress": {
    "quiz_completion_rate": 60.0,
    "interview_completion_rate": 66.67
  }
}
```

---

## Error Responses

All error responses follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

### Common HTTP Status Codes
- `200 OK` - Request successful
- `201 Created` - Resource created
- `400 Bad Request` - Invalid request data
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - User not allowed to access resource
- `404 Not Found` - Resource not found
- `422 Unprocessable Entity` - Validation error
- `500 Internal Server Error` - Server error

---

## Rate Limiting

Currently no rate limiting is implemented. For production, consider adding:
- 100 requests per minute per user
- 1000 requests per hour per IP

---

## API Health Check

**GET** `/health`

**Response:** (200 OK)
```json
{
  "status": "healthy",
  "service": "VidyāMitra Backend"
}
```

---

## Swagger Documentation

Access interactive API documentation at:
```
http://localhost:8000/docs
```

Alternative documentation (ReDoc):
```
http://localhost:8000/redoc
```

---

**API Version**: 1.0.0  
**Last Updated**: February 2026
