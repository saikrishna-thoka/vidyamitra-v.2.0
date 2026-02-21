# VidyāMitra - AI-Powered Career Guidance Platform

A production-ready platform that leverages AI to help users with career guidance, skill assessment, and professional development.

## Tech Stack

### Backend
- **Framework**: FastAPI 0.104.1 (Python 3.14)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **AI**: Google Gemini API (google-generativeai)
- **Authentication**: JWT (python-jose) with bcrypt password hashing
- **Documentation**: Swagger/OpenAPI
- **CORS**: FastAPI middleware

### Frontend
- **Framework**: Angular 17
- **HTTP Client**: HttpClient with interceptors
- **Routing**: Lazy-loaded feature modules
- **Styling**: SCSS
- **State**: Forms (Reactive Forms)

## Project Structure

```
VidyaMitra/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application entry point
│   │   ├── core/
│   │   │   ├── config.py          # Configuration management
│   │   │   ├── database.py        # Database setup
│   │   │   └── security.py        # JWT & password hashing
│   │   ├── models/
│   │   │   └── models.py          # SQLAlchemy ORM models
│   │   ├── schemas/
│   │   │   └── schemas.py         # Pydantic request/response schemas
│   │   ├── routers/
│   │   │   ├── auth.py            # Authentication endpoints
│   │   │   ├── resume.py          # Resume management
│   │   │   ├── career.py          # Career guidance
│   │   │   ├── quiz.py            # Quiz generation & submission
│   │   │   ├── interview.py       # Mock interviews
│   │   │   └── progress.py        # Progress tracking
│   │   ├── services/
│   │   │   └── gemini_service.py  # Google Gemini AI integration
│   │   └── utils/
│   │       └── helpers.py         # Utility functions
│   ├── requirements.txt            # Python dependencies
│   ├── .env                       # Environment variables
│   └── schema.sql                 # PostgreSQL schema
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── services/
│   │   │   │   └── api.service.ts       # HTTP service
│   │   │   ├── core/
│   │   │   │   ├── guards/
│   │   │   │   │   └── auth.guard.ts    # Route protection
│   │   │   │   ├── interceptors/
│   │   │   │   │   └── auth.interceptor.ts
│   │   │   │   └── core.module.ts
│   │   │   ├── shared/
│   │   │   │   └── shared.module.ts
│   │   │   ├── features/
│   │   │   │   ├── auth/
│   │   │   │   ├── dashboard/
│   │   │   │   ├── resume/
│   │   │   │   ├── quiz/
│   │   │   │   ├── interview/
│   │   │   │   └── progress/
│   │   │   ├── app.module.ts
│   │   │   ├── app-routing.module.ts
│   │   │   └── app.component.ts
│   │   ├── environments/
│   │   ├── index.html
│   │   ├── main.ts
│   │   └── styles.scss
│   ├── angular.json
│   ├── tsconfig.json
│   └── package.json
│
└── README.md
```

## Features

### 1. Authentication
- User registration with email and password
- JWT-based login/logout
- Password hashing with bcrypt
- Protected routes using AuthGuard

### 2. Resume Management
- Upload PDF/TXT resumes
- AI-powered resume analysis via Gemini
- Extract strengths, skill gaps, and recommended roles
- Store analysis results in PostgreSQL

### 3. Skill Gap Analysis
- Evaluate skills for target roles
- Identify skill gaps
- Priority-ranked recommendations
- Estimated time to improve

### 4. Learning Plan Generation
- AI-generated personalized learning paths
- 12-week structured plan
- Weekly milestones and objectives
- Learning resources recommendations

### 5. Quiz Platform
- AI-generated quizzes on various topics
- Multiple difficulty levels
- Automatic scoring
- Performance tracking

### 6. Mock Interviews
- AI-generated interview questions
- Support for technical, HR, and behavioral interviews
- AI-powered answer evaluation
- Interview score calculation

### 7. Progress Tracking
- Dashboard with statistics
- Quiz and interview completion rates
- Average scores tracking
- Learning goals monitoring

## Setup Instructions

### Prerequisites
- Python 3.14+
- PostgreSQL 12+
- Node.js 18+ and npm
- Google Gemini API key

### Backend Setup

1. **Clone the repository**
```bash
cd VidyaMitra/backend
```

2. **Create and activate virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
Edit `.env` file with your settings:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/vidyamitra_db
SECRET_KEY=your-secret-key-here
GEMINI_API_KEY=your-gemini-api-key-here
```

5. **Create PostgreSQL database**
```bash
# Windows (PowerShell)
psql -U postgres -f schema.sql

# macOS/Linux
psql -U postgres -f schema.sql
```

Or use:
```sql
CREATE DATABASE vidyamitra_db;
```

6. **Run database migrations**
```bash
# The tables are created automatically when FastAPI starts
# (see Base.metadata.create_all() in main.py)
```

7. **Start the backend server**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API documentation will be available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd VidyaMitra/frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Update API URL (if needed)**
Edit `src/environments/environment.ts`:
```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000/api'
};
```

4. **Start the Angular development server**
```bash
npm start
```

or

```bash
ng serve --open
```

The application will be available at: http://localhost:4200

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get JWT token
- `GET /api/auth/me` - Get current user info

### Resume
- `POST /api/resume/upload` - Upload and analyze resume
- `GET /api/resume/list` - Get all user's resumes
- `GET /api/resume/{id}` - Get specific resume
- `DELETE /api/resume/{id}` - Delete resume

### Career
- `POST /api/career/skill-gap` - Evaluate skill gaps
- `POST /api/career/learning-plan` - Generate learning plan

### Quiz
- `POST /api/quiz/generate` - Generate quiz
- `GET /api/quiz/list` - Get all quizzes
- `GET /api/quiz/{id}` - Get specific quiz
- `POST /api/quiz/{id}/submit` - Submit quiz answers
- `DELETE /api/quiz/{id}` - Delete quiz

### Interview
- `POST /api/interview/start` - Start mock interview
- `GET /api/interview/{id}/next-question` - Get next question
- `POST /api/interview/{id}/answer` - Submit answer
- `POST /api/interview/{id}/submit` - Submit interview
- `GET /api/interview/list` - Get all interviews
- `GET /api/interview/{id}` - Get specific interview

### Progress
- `GET /api/progress/me` - Get user progress
- `GET /api/progress/dashboard` - Get dashboard statistics

## Testing with Postman

1. **Import Collection**: Create a new Postman collection
2. **Set Base URL**: `http://localhost:8000/api`
3. **Authentication Flow**:
   - Register: POST `/auth/register`
   - Login: POST `/auth/login` (saves token)
   - Use Bearer token in Authorization header for protected routes

## Environment Variables

### Backend (.env)
```env
# Database
DATABASE_URL=postgresql://vidyamitra_user:password@localhost:5432/vidyamitra_db

# JWT
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Gemini API
GEMINI_API_KEY=your-gemini-api-key

# CORS
ALLOWED_ORIGINS=["http://localhost:4200","http://localhost:8000"]
```

### Frontend (environment.ts)
```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000/api'
};
```

## Database Schema

### Tables
- **users**: User accounts and authentication
- **resumes**: Uploaded resumes and analysis
- **quizzes**: Quiz questions and user submissions
- **interviews**: Mock interview sessions
- **progress**: User learning progress tracking

## Security Features

1. **Password Security**
   - Bcrypt hashing with salt rounds
   - Minimum 8 character requirement
   - Never store plain passwords

2. **JWT Authentication**
   - Secure token generation and verification
   - Token expiration (30 minutes default)
   - Bearer token validation

3. **CORS Protection**
   - Configured allowed origins
   - Credential support enabled
   - Method and header restrictions

4. **Input Validation**
   - Pydantic schemas for all requests
   - Email validation
   - File type restrictions (PDF, TXT)

## Deployment Considerations

### Production Backend
```bash
# Use production settings
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker

# Or with uvicorn
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Production Frontend
```bash
# Build for production
ng build --configuration production

# Deploy dist/vidyamitra to your hosting service
```

### Database Backup
```bash
# Backup PostgreSQL
pg_dump vidyamitra_db > backup.sql

# Restore from backup
psql vidyamitra_db < backup.sql
```

## Troubleshooting

### Database Connection Issues
- Verify PostgreSQL is running
- Check DATABASE_URL in .env
- Ensure user has correct permissions

### Gemini API Errors
- Verify GEMINI_API_KEY is set correctly
- Check API quota and limits
- Review error logs in console

### CORS Issues
- Ensure frontend URL is in ALLOWED_ORIGINS
- Clear browser cache
- Check that API is running on correct port

### Module Not Found (Angular)
```bash
npm install
ng serve --poll 2000
```

## Performance Optimization

### Backend
- Database connection pooling enabled
- Query optimization with indexes
- Response caching for frequently accessed data

### Frontend
- Lazy-loaded feature modules
- HTTP interceptor for token management
- Angular change detection optimization

## Future Enhancements

1. **Advanced AI Features**
   - Resume parsing with NLP
   - Skill prediction algorithms
   - Career path recommendations

2. **Social Features**
   - User mentorship matching
   - Career discussion forums
   - Peer feedback on projects

3. **Integration**
   - LinkedIn profile import
   - Job board integration
   - Calendar for learning schedules

4. **Analytics**
   - User journey analytics
   - Learning effectiveness metrics
   - Career outcome tracking

## Support & Contact

For issues or questions:
1. Check the documentation
2. Review error logs
3. Check GitHub issues
4. Contact support team

## License

MIT License - See LICENSE file for details

## Contributors

- Architecture & Backend: Senior Full-Stack Architect
- Frontend: Angular Development Team
- AI Integration: Gemini API Team

---

**Last Updated**: February 2026
**Version**: 1.0.0
