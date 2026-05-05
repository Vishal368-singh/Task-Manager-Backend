import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = "Task Manager API"
    PROJECT_VERSION = "1.0.0"
    
    # Database
    DATABASE_URL = os.getenv(
        "DATABASE_URL", 
        "postgresql://user:postgres%40321@localhost:5432/Task-Manager"
    )
    
    # JWT
    SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-this-in-production")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30
    REFRESH_TOKEN_EXPIRE_DAYS = 7
    
    # CORS - Allow all localhost origins for development
    CORS_ORIGINS = ["http://localhost:4200"]
    CORS_CREDENTIALS = True
    CORS_METHODS = ["*"]
    CORS_HEADERS = ["*"]
    # API
    API_PREFIX = "/api"

settings = Settings()
