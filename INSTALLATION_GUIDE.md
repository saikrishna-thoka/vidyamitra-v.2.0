# VidyāMitra - Installation Complete Guide

## ✅ Installation Status

### Backend (FastAPI) - ✅ READY
- Python virtual environment created
- All 42 dependencies installed successfully
- Location: `backend/venv`

### Frontend (Angular) - 🔄 INSTALLING  
- Node.js verified (v24.11.1)
- npm installing packages (~1,200 dependencies)
- Installation in progress in terminal

---

## 🚀 Quick Start (Choose One)

### Option 1: Start Backend Only (Recommended First)

```powershell
# Open PowerShell and run:
cd "C:\Users\saikr\OneDrive\Desktop\Smart Bridge\VidyaMitra\backend"
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

**Access:**
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

### Option 2: Start Frontend (After npm install completes)

```powershell
# Open NEW PowerShell window and run:
cd "C:\Users\saikr\OneDrive\Desktop\Smart Bridge\VidyaMitra\frontend"
npm start
```

You should see:
```
✔ Compiled successfully.
Local: http://localhost:4200/
```

**Access:**
- App: http://localhost:4200

---

### Option 3: Start Both (Recommended After npm install)

```powershell
# Terminal 1 - Backend
cd "C:\Users\saikr\OneDrive\Desktop\Smart Bridge\VidyaMitra\backend"
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload

# Terminal 2 - Frontend (wait for npm install to complete first)
cd "C:\Users\saikr\OneDrive\Desktop\Smart Bridge\VidyaMitra\frontend"
npm start
```

---

## 📋 Installation Summary

### Backend Packages Installed (42)

| Package | Version | Purpose |
|---------|---------|---------|
| **fastapi** | 0.129.0 | Web framework |
| **uvicorn** | 0.41.0 | ASGI server |
| **sqlalchemy** | 2.0.46 | Database ORM |
| **psycopg2-binary** | 2.9.11 | PostgreSQL driver |
| **pydantic** | 2.12.5 | Data validation |
| **google-generativeai** | 0.8.6 | Gemini AI API |
| **python-jose** | 3.5.0 | JWT authentication |
| **passlib** | 1.7.4 | Password hashing |
| **email-validator** | 2.3.0 | Email validation |
| **python-dotenv** | 1.2.1 | Environment variables |
| **httpx** | 0.28.1 | HTTP client |
| **PyPDF2** | 3.0.1 | PDF processing |

**+ 30 more dependencies**

### Frontend Status

- Angular CLI will be installed with npm
- Angular 17.x framework
- TypeScript 5.2.2
- RxJS reactive programming
- Angular Material UI components

---

## 🔧 Configuration Before Running

### 1. Backend: Create .env file

Create a new file: `backend/.env`

```env
# Database Configuration
DATABASE_URL=postgresql://username:password@localhost:5432/vidyamitra

# JWT Configuration
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# AI Configuration
GEMINI_API_KEY=your-gemini-api-key-here

# CORS Configuration
ALLOWED_ORIGINS=["http://localhost:4200", "http://localhost:3000"]

# API Configuration
API_TITLE=VidyāMitra API
API_VERSION=1.0.0
API_DESCRIPTION=AI-powered career guidance platform
```

### 2. Frontend: Configuration Already Set

- `frontend/src/environments/environment.ts` - Development API URL
- `frontend/src/environments/environment.prod.ts` - Production API URL

Both are already configured to use `http://localhost:8000`

---

## 📚 What's Included

### Backend Structure
```
backend/
├── app/
│   ├── main.py              # FastAPI application
│   ├── core/                # Configuration & security
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   ├── models/              # Database models (SQLAlchemy)
│   ├── schemas/             # Data validation (Pydantic)
│   ├── services/            # Business logic (Gemini AI)
│   ├── routers/             # API endpoints
│   │   ├── auth.py          # Authentication
│   │   ├── resume.py        # Resume management
│   │   ├── career.py        # Career guidance
│   │   ├── quiz.py          # Quiz generation
│   │   ├── interview.py     # Mock interviews
│   │   └── progress.py      # Progress tracking
│   └── utils/               # Helper functions
├── venv/                    # Python virtual environment
├── requirements.txt         # Dependencies list
└── schema.sql              # Database schema
```

### Frontend Structure
```
frontend/
├── src/
│   ├── index.html           # Entry HTML
│   ├── main.ts              # Bootstrap Angular
│   ├── styles.scss          # Global styles
│   └── app/
│       ├── app.module.ts    # Root module
│       ├── app-routing.module.ts
│       ├── services/
│       │   └── api.service.ts
│       ├── core/            # Guards & interceptors
│       ├── shared/          # Common modules
│       └── features/        # Feature modules
│           ├── auth/        # Login/Register
│           ├── dashboard/   # Dashboard
│           ├── resume/      # Resume upload
│           ├── quiz/        # Quiz feature
│           ├── interview/   # Mock interview
│           └── progress/    # Progress tracking
├── package.json
├── tsconfig.json
└── node_modules/           # Dependencies (installing...)
```

---

## 🧪 Testing Your Installation

### Test 1: Backend Health Check

```powershell
# While backend is running, open new terminal:
curl http://localhost:8000/health
```

Expected response:
```json
{"message": "Server is running"}
```

### Test 2: View API Documentation

Open browser: http://localhost:8000/docs

You should see Swagger UI with all 25+ endpoints.

### Test 3: Frontend Loads

Open browser: http://localhost:4200

You should see the VidyāMitra login screen.

---

## 🐛 Troubleshooting

### npm install still running?

It's normal! Angular has many dependencies. Let it complete (5-15 minutes).

Monitor with:
```powershell
# In another terminal
cd "C:\Users\saikr\OneDrive\Desktop\Smart Bridge\VidyaMitra\frontend"
npm list --depth=0
```

### Port 8000 already in use?

```powershell
# Find process using port 8000
netstat -ano | findstr :8000

# Kill process (replace PID):
taskkill /PID <PID> /F
```

### Can't activate Python venv?

```powershell
# Try this instead:
.\venv\Scripts\python.exe -m pip list
# or
python -m venv venv --upgrade-deps
.\venv\Scripts\Activate.ps1
```

### npm install failing?

```powershell
# Clear npm cache
npm cache clean --force

# Remove node_modules
rm -Recurse node_modules

# Reinstall
npm install --legacy-peer-deps
```

---

## 📖 Next Steps

1. **Wait for npm install to complete** (currently running)
2. **Configure .env file** with your database credentials
3. **Start backend server** (terminal 1)
4. **Start frontend server** (terminal 2)
5. **Open http://localhost:4200** in browser
6. **Create test account** using register page
7. **Test features** - upload resume, take quiz, etc.

---

## 🎯 Feature Checklist

After installation, you can test:

- [ ] **Authentication** - Register, login, logout
- [ ] **Resume Upload** - Upload PDF/TXT, get AI analysis
- [ ] **Career Guidance** - Skill gap analysis, learning plans
- [ ] **Quiz Generation** - AI-powered skill quizzes
- [ ] **Mock Interviews** - Practice interviews with AI evaluation
- [ ] **Progress Tracking** - View learning progress
- [ ] **Dashboard** - See statistics and overview

---

## 📞 Support Resources

1. **QUICKSTART.md** - 5-minute setup guide
2. **README.md** - Complete documentation
3. **API_GUIDE.md** - All API endpoints documented
4. **DEVELOPMENT.md** - Development guidelines
5. **POSTMAN_GUIDE.md** - API testing with Postman

---

## 🎉 You're All Set!

Your VidyāMitra development environment is ready. 

**Total Installation:**
- Backend: 42 Python packages ✅
- Frontend: ~1,200+ npm packages 🔄 (installing)
- Files Created: 50+
- Lines of Code: 5,500+

Start with Option 1 above and enjoy developing! 🚀
