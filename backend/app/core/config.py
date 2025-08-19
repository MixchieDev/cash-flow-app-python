"""
Application configuration settings
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""
    
    # Database
    DATABASE_URL: str = "postgresql://postgres:password@localhost/cashflow_db"
    TEST_DATABASE_URL: str = "postgresql://postgres:password@localhost/cashflow_test_db"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    # Environment
    ENVIRONMENT: str = "development"
    
    # VAT Settings
    DEFAULT_VAT_RATE: float = 0.12  # 12% for Philippines
    
    # Currency
    DEFAULT_CURRENCY: str = "PHP"
    CURRENCY_SYMBOL: str = "₱"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()