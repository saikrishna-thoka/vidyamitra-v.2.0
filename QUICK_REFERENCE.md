# 🚀 VidyāMitra Quick Start Card

## Installation Status
- ✅ **Backend:** FastAPI + 42 Python packages - READY
- 🔄 **Frontend:** Angular (npm installing) - IN PROGRESS
- ✅ **Documentation:** 7 guides created

---

## Start Backend (Ready Now!) ⚡

```powershell
cd "C:\Users\saikr\OneDrive\Desktop\Smart Bridge\VidyaMitra\backend"
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

**Then Open:**
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

---

## Start Frontend (After npm finishes) ⚡

```powershell
cd "C:\Users\saikr\OneDrive\Desktop\Smart Bridge\VidyaMitra\frontend"
npm start
```

**Then Open:**
- Frontend: http://localhost:4200

---

## Check npm Status

```powershell
cd "C:\Users\saikr\OneDrive\Desktop\Smart Bridge\VidyaMitra\frontend"
npm list --depth=0
```

---

## First Test: Create Account

1. Go to http://localhost:4200
2. Click "Register"
3. Fill in: email, username, full name, password
4. Click "Register"
5. Login with credentials

---

## Backend Packages (42)

**Core:**
- fastapi 0.129.0
- uvicorn 0.41.0
- sqlalchemy 2.0.46
- pydantic 2.12.5

**AI:**
- google-generativeai 0.8.6

**Auth:**
- python-jose 3.5.0
- passlib 1.7.4

**Utils:**
- PyPDF2 3.0.1
- python-dotenv 1.2.1
- httpx 0.28.1

+ 30 more dependencies ✅

---

## Documentation Files

| File | Content |
|------|---------|
| README.md | Complete guide |
| QUICKSTART.md | 5-min setup |
| API_GUIDE.md | All endpoints |
| DEVELOPMENT.md | Dev guidelines |
| INSTALLATION_GUIDE.md | Setup help |
| POSTMAN_GUIDE.md | API testing |

---

## Project Structure

```
VidyaMitra/
├── backend/              FastAPI app
│   ├── app/
│   │   ├── main.py       Application entry
│   │   ├── routers/      6 API routers
│   │   ├── models/       5 DB models
│   │   └── services/     Gemini AI
│   └── venv/             Python env ✅
│
├── frontend/             Angular app
│   ├── src/app/
│   │   ├── features/     6 modules
│   │   └── services/     API client
│   └── node_modules/     npm packages 🔄
│
└── Docs/                 7 guides ✅
```

---

## API Endpoints (25+)

| Feature | Endpoints |
|---------|-----------|
| Auth | register, login, me |
| Resume | upload, list, get, delete |
| Career | skill-gap, learning-plan |
| Quiz | generate, list, get, submit |
| Interview | start, next, answer, submit |
| Progress | me, dashboard |

---

## Features Available

- ✅ User Authentication (JWT)
- ✅ Resume Upload & AI Analysis
- ✅ Skill Gap Evaluation
- ✅ Learning Plan Generation
- ✅ Quiz Generation & Scoring
- ✅ Mock Interviews with AI
- ✅ Progress Tracking

---

## Troubleshooting

**Port 8000 busy?**
```powershell
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**npm install slow?**
- Normal! First time takes 5-15 minutes
- Monitor with: `npm list --depth=0`

**Python venv issue?**
```powershell
python -m venv venv --upgrade-deps
.\venv\Scripts\Activate.ps1
```

---

## Next Steps

1. ⏳ Wait for npm install to complete
2. 🔧 Create `.env` in backend folder
3. ▶️ Start backend server
4. ▶️ Start frontend server
5. 📝 Create test account
6. 🧪 Test features

---

## Key Files Location

```
C:\Users\saikr\OneDrive\Desktop\Smart Bridge\VidyaMitra\
├── backend/venv              (Python environment)
├── frontend/node_modules     (npm packages - installing)
└── All documentation files    (guides and references)
```

---

## Version Info

- Python: 3.14
- FastAPI: 0.129.0
- Angular: 17.x
- Node: v24.11.1
- npm: 11.6.2
- TypeScript: 5.2.2
- PostgreSQL: (schema provided)

---

## Backend Commands Reference

```powershell
# Activate environment
.\venv\Scripts\Activate.ps1

# Start server
uvicorn app.main:app --reload

# List packages
pip list

# Install new package
pip install package-name

# Check health
curl http://localhost:8000/health
```

---

## Frontend Commands Reference

```powershell
# Start dev server
npm start

# Build for production
npm run build

# List packages
npm list --depth=0

# Install packages
npm install

# Run tests
ng test
```

---

**Status:** ✅ Ready for Development

See INSTALLATION_COMPLETE.md for detailed info or
QUICKSTART.md for 5-minute setup guide.

**🚀 Let's build something amazing!**
