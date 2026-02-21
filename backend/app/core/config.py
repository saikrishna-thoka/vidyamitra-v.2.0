"""
Application configuration settings.
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/vidyamitra"
    
    # JWT
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # API Keys
    GEMINI_API_KEY: str = ""
    
    # CORS
    ALLOWED_ORIGINS: list = [
        "http://localhost:4200",
        "http://localhost:8000",
        "http://127.0.0.1:4200",
        "http://127.0.0.1:8000",
    ]
    
    # API Documentation
    API_TITLE: str = "VidyāMitra Career Guidance Platform"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "AI-powered career guidance and mentorship platform"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
