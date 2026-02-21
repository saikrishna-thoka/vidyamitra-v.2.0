# VidyāMitra - Development Guidelines

## Code Organization

### Backend Structure

```
backend/app/
├── main.py                          # FastAPI app initialization
├── core/
│   ├── config.py                   # Settings from environment
│   ├── database.py                 # SQLAlchemy setup
│   └── security.py                 # JWT & password utilities
├── models/
│   └── models.py                   # SQLAlchemy ORM models
├── schemas/
│   └── schemas.py                  # Pydantic validation schemas
├── routers/
│   ├── auth.py                     # Authentication endpoints
│   ├── resume.py                   # Resume management
│   ├── career.py                   # Career guidance
│   ├── quiz.py                     # Quiz operations
│   ├── interview.py                # Interview sessions
│   └── progress.py                 # Progress tracking
├── services/
│   └── gemini_service.py           # AI/Gemini integration
└── utils/
    └── helpers.py                  # Utility functions
```

### Frontend Structure

```
frontend/src/
├── app/
│   ├── core/
│   │   ├── guards/                 # Route guards (auth)
│   │   ├── interceptors/           # HTTP interceptors
│   │   └── core.module.ts          # Core module
│   ├── shared/
│   │   └── shared.module.ts        # Shared components/pipes
│   ├── services/
│   │   └── api.service.ts          # HTTP API calls
│   ├── features/
│   │   ├── auth/                   # Login/Register
│   │   ├── dashboard/              # Main dashboard
│   │   ├── resume/                 # Resume upload
│   │   ├── quiz/                   # Quiz interface
│   │   ├── interview/              # Interview sessions
│   │   └── progress/               # Progress tracking
│   ├── app.module.ts               # Root module
│   ├── app-routing.module.ts       # Routes
│   └── app.component.ts            # Root component
├── environments/
│   ├── environment.ts              # Dev config
│   └── environment.prod.ts         # Prod config
└── index.html
```

## Coding Standards

### Backend (Python)

1. **PEP 8 Compliance**
   ```bash
   # Format code
   black app/
   
   # Check style
   flake8 app/
   
   # Type checking
   mypy app/
   ```

2. **Naming Conventions**
   - Functions/variables: `snake_case`
   - Classes: `PascalCase`
   - Constants: `UPPER_SNAKE_CASE`

3. **Docstrings**
   ```python
   def analyze_resume(resume_text: str) -> Dict[str, Any]:
       """
       Analyze resume text using Gemini API.
       
       Args:
           resume_text: The resume content as text
           
       Returns:
           Dictionary with analysis results
           
       Raises:
           ValueError: If resume text is empty
       """
       pass
   ```

4. **Error Handling**
   ```python
   try:
       result = process_data()
   except ValueError as e:
       logger.error(f"Validation error: {e}")
       raise HTTPException(status_code=400, detail=str(e))
   except Exception as e:
       logger.error(f"Unexpected error: {e}")
       raise HTTPException(status_code=500, detail="Internal server error")
   ```

### Frontend (Angular/TypeScript)

1. **TypeScript Best Practices**
   ```typescript
   // Use strict mode
   "strict": true
   
   // Type everything
   function calculateScore(answers: Record<string, string>): number {
       let score: number = 0;
       return score;
   }
   ```

2. **Component Structure**
   ```typescript
   @Component({
       selector: 'app-feature',
       templateUrl: './feature.component.html',
       styleUrls: ['./feature.component.scss']
   })
   export class FeatureComponent implements OnInit {
       // Properties
       data: any;
       
       // Constructor with DI
       constructor(private service: ApiService) {}
       
       // Lifecycle hooks
       ngOnInit(): void {
           this.loadData();
       }
       
       // Public methods
       public loadData(): void {}
       
       // Private methods
       private calculateResult(): void {}
   }
   ```

3. **Service Injection**
   ```typescript
   // Always use providedIn: 'root'
   @Injectable({
       providedIn: 'root'
   })
   export class ApiService {
       constructor(private http: HttpClient) {}
   }
   ```

4. **Reactive Forms**
   ```typescript
   this.form = this.fb.group({
       email: ['', [Validators.required, Validators.email]],
       password: ['', [Validators.required, Validators.minLength(8)]]
   });
   ```

## Testing

### Backend Testing

```python
# tests/test_auth.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_user():
    response = client.post(
        "/api/auth/register",
        json={
            "email": "test@example.com",
            "username": "testuser",
            "password": "TestPass123"
        }
    )
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"

def test_login_user():
    response = client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "TestPass123"
        }
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
```

### Frontend Testing

```typescript
// src/app/services/api.service.spec.ts
import { TestBed } from '@angular/core/testing';
import { HttpClientTestingModule, HttpTestingController } from '@angular/common/http/testing';
import { ApiService } from './api.service';

describe('ApiService', () => {
  let service: ApiService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [HttpClientTestingModule],
      providers: [ApiService]
    });
    service = TestBed.inject(ApiService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  it('should register user', () => {
    const mockResponse = { id: 1, email: 'test@example.com' };
    
    service.register({ email: 'test@example.com' }).subscribe(result => {
      expect(result).toEqual(mockResponse);
    });

    const req = httpMock.expectOne('/api/auth/register');
    expect(req.request.method).toBe('POST');
    req.flush(mockResponse);
  });
});
```

## Database Migrations

### Creating a New Table

1. **Update SQLAlchemy Model**
   ```python
   # app/models/models.py
   class NewModel(Base):
       __tablename__ = "new_models"
       
       id = Column(Integer, primary_key=True)
       name = Column(String(255), nullable=False)
       created_at = Column(DateTime, default=datetime.utcnow)
   ```

2. **Create Pydantic Schema**
   ```python
   # app/schemas/schemas.py
   class NewModelResponse(BaseModel):
       id: int
       name: str
       created_at: datetime
   ```

3. **Create Router**
   ```python
   # app/routers/new_model.py
   from fastapi import APIRouter
   
   router = APIRouter(prefix="/api/new-model", tags=["New Model"])
   
   @router.post("/")
   def create_item(item: NewModelRequest, db: Session = Depends(get_db)):
       pass
   ```

4. **Include in Main App**
   ```python
   # app/main.py
   from app.routers import new_model
   app.include_router(new_model.router)
   ```

## Deployment Checklist

### Backend Pre-Deployment

- [ ] Update VERSION in config
- [ ] Set `DEBUG=False`
- [ ] Use strong `SECRET_KEY`
- [ ] Configure production database
- [ ] Set up logging
- [ ] Enable HTTPS
- [ ] Configure ALLOWED_ORIGINS for CORS
- [ ] Test all endpoints
- [ ] Run security scan
- [ ] Set up monitoring/alerts

### Frontend Pre-Deployment

- [ ] Build for production
- [ ] Run all tests
- [ ] Check bundle size
- [ ] Update API base URL
- [ ] Configure CSP headers
- [ ] Set up SSL certificate
- [ ] Test all features
- [ ] Performance audit
- [ ] SEO optimization

## Performance Optimization

### Backend

1. **Database**
   ```python
   # Add indexes
   CREATE INDEX idx_users_email ON users(email);
   
   # Use connection pooling
   pool_size=20
   max_overflow=40
   ```

2. **Caching**
   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=128)
   def get_quiz_cache(quiz_id: int):
       return db.query(Quiz).get(quiz_id)
   ```

3. **Async**
   ```python
   @app.post("/heavy-operation")
   async def heavy_operation():
       result = await process_data_async()
       return result
   ```

### Frontend

1. **Bundle Size**
   ```bash
   ng build --prod --stats-json
   webpack-bundle-analyzer dist/stats.json
   ```

2. **Lazy Loading**
   ```typescript
   // Already implemented in app-routing.module.ts
   {
       path: 'quiz',
       loadChildren: () => import('./features/quiz/quiz.module')
   }
   ```

3. **Change Detection**
   ```typescript
   @Component({
       selector: 'app-component',
       changeDetection: ChangeDetectionStrategy.OnPush
   })
   ```

## Debugging

### Backend Debugging

```python
# Enable SQL logging
echo=True  # in database.py

# Use logging
import logging
logger = logging.getLogger(__name__)
logger.debug("Debug message")

# Use debugger
import pdb; pdb.set_trace()
```

### Frontend Debugging

```typescript
// Use Angular DevTools extension
// Chrome DevTools -> Sources tab
// VSCode Debugger

// Enable detailed logging
export class DebugService {
    log(message: string, data?: any): void {
        console.log(`[DEBUG] ${message}`, data);
    }
}
```

## Git Workflow

```bash
# Create feature branch
git checkout -b feature/add-new-feature

# Make changes and commit
git add .
git commit -m "feat: add new feature description"

# Push to remote
git push origin feature/add-new-feature

# Create pull request
# Review and merge
```

### Commit Message Convention

```
feat: add new feature
fix: fix bug
docs: update documentation
style: format code
refactor: refactor code
test: add tests
chore: update dependencies
```

## Dependencies Management

### Backend

```bash
# Update requirements
pip list --outdated
pip install -U package_name

# Generate requirements
pip freeze > requirements.txt

# Security check
pip install safety
safety check
```

### Frontend

```bash
# Check outdated packages
npm outdated

# Update packages
npm update

# Audit security
npm audit
npm audit fix
```

## Environment Setup for New Developer

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your values
python -m pytest  # Run tests

# Frontend
cd frontend
node --version  # Ensure 18+
npm install
npm start

# Both should run successfully without errors
```

---

**Last Updated**: February 2026
**Version**: 1.0.0
