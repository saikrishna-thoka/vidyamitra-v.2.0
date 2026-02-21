# VidyāMitra - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Backend Setup (Terminal 1)

```bash
# Navigate to backend
cd VidyaMitra/backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Or (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start PostgreSQL (ensure it's running)
# Windows: Services → PostgreSQL
# macOS: brew services start postgresql
# Linux: sudo systemctl start postgresql

# Run backend
uvicorn app.main:app --reload
```

✅ Backend running at: http://localhost:8000
📚 API docs at: http://localhost:8000/docs

### Step 2: Frontend Setup (Terminal 2)

```bash
# Navigate to frontend
cd VidyaMitra/frontend

# Install dependencies
npm install

# Start Angular dev server
npm start
```

✅ Frontend running at: http://localhost:4200

### Step 3: Test the Application

1. **Register**
   - Go to http://localhost:4200/register
   - Create an account

2. **Login**
   - Use your credentials to login
   - You'll be redirected to dashboard

3. **Test Features**
   - Upload Resume (PDF/TXT)
   - Generate Quiz
   - Start Mock Interview
   - View Progress

## 🔧 Environment Configuration

### Backend .env File
```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/vidyamitra_db
SECRET_KEY=dev-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
GEMINI_API_KEY=your-api-key-here
ALLOWED_ORIGINS=["http://localhost:4200"]
API_TITLE=VidyāMitra
API_VERSION=1.0.0
API_DESCRIPTION=AI Career Guidance Platform
```

### Frontend environment.ts
```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000/api'
};
```

## 📊 Test Data

### Sample User
```
Email: test@example.com
Password: TestPass123
Username: testuser
```

### Generate Sample Resume Text (for testing)
```
SOFTWARE ENGINEER
john.doe@email.com | (555) 123-4567

PROFESSIONAL SUMMARY
Experienced software engineer with 5 years in full-stack development.
Proficient in Python, JavaScript, React, and PostgreSQL.

SKILLS
- Backend: Python, FastAPI, Django, PostgreSQL
- Frontend: React, Angular, JavaScript, TypeScript
- DevOps: Docker, AWS, CI/CD
- Other: REST APIs, Microservices, Agile

EXPERIENCE
Senior Developer, Tech Corp (2022-Present)
- Led team of 5 developers
- Architected scalable backend services
- Improved performance by 40%

Developer, StartUp Inc (2020-2022)
- Built React applications
- Developed REST APIs
- Mentored junior developers

EDUCATION
B.S. in Computer Science, University (2020)

CERTIFICATIONS
- AWS Solutions Architect
- Google Cloud Professional
```

## 🔐 API Authentication

### 1. Register
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "username",
    "full_name": "Full Name",
    "password": "SecurePass123"
  }'
```

### 2. Login
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePass123"
  }'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Use Token in Requests
```bash
curl -X GET http://localhost:8000/api/auth/me \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## 📝 Common Tasks

### Upload a Resume
```bash
curl -X POST http://localhost:8000/api/resume/upload \
  -H "Authorization: Bearer TOKEN" \
  -F "file=@resume.pdf"
```

### Generate Quiz
```bash
curl -X POST http://localhost:8000/api/quiz/generate \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Python",
    "num_questions": 5,
    "difficulty": "medium"
  }'
```

### Start Interview
```bash
curl -X POST http://localhost:8000/api/interview/start \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "position": "Senior Developer",
    "interview_type": "technical"
  }'
```

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is available
# Windows
netstat -ano | findstr :8000

# macOS/Linux
lsof -i :8000

# Kill process if needed (Windows)
taskkill /PID <PID> /F
```

### PostgreSQL connection error
```bash
# Test connection
psql -U postgres -h localhost

# Check status (macOS)
brew services list

# Start service (macOS)
brew services start postgresql
```

### Angular compilation error
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear Angular cache
ng cache clean
```

### CORS error
- Check ALLOWED_ORIGINS in backend .env
- Verify frontend URL matches
- Restart backend after env changes

## 📚 Useful Commands

```bash
# Backend - Format code
black app/

# Backend - Type checking
mypy app/

# Frontend - Format code
npm run lint

# Frontend - Build for production
ng build --configuration production

# Frontend - Run unit tests
ng test

# Database - Connect to PostgreSQL
psql -U postgres vidyamitra_db

# Database - View tables
\dt

# Database - View schema
\d tablename
```

## 🔗 Important Links

- Backend API Docs: http://localhost:8000/docs
- Backend Health: http://localhost:8000/health
- Frontend: http://localhost:4200
- PostgreSQL: localhost:5432

## ✅ Verification Checklist

- [ ] Python 3.14+ installed
- [ ] PostgreSQL running
- [ ] Node.js 18+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] .env configured
- [ ] Backend running (port 8000)
- [ ] Frontend running (port 4200)
- [ ] Can register user
- [ ] Can login with credentials
- [ ] Can upload resume
- [ ] Can generate quiz
- [ ] Can start interview

## 🎯 Next Steps

1. **Customize Features**
   - Modify quiz difficulty levels
   - Adjust interview question count
   - Customize learning plan weeks

2. **Set Up Production**
   - Use production database
   - Set up SSL/TLS
   - Configure CDN for frontend assets
   - Use environment secrets manager

3. **Deploy**
   - Backend: Heroku, AWS, DigitalOcean
   - Frontend: Vercel, Netlify, AWS S3 + CloudFront

## 📞 Support

For detailed API documentation, visit:
http://localhost:8000/docs

For more information, see:
- README.md - Full documentation
- API_GUIDE.md - Detailed API reference
- DEVELOPMENT.md - Development setup
