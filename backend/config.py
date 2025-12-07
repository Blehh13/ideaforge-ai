"""Configuration management for IdeaForge."""
import os
from typing import Optional
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # API Keys
    gemini_api_key: str
    openai_api_key: Optional[str] = None
    
    # Server
    port: int = 8000
    host: str = "0.0.0.0"
    environment: str = "development"
    debug: bool = False
    
    # CORS
    cors_origins: list[str] = ["*"]
    
    # API Info
    api_title: str = "IdeaForge API"
    api_version: str = "2.0.0"
    
    # AI Config
    ai_model: str = "gemini-pro"
    ai_temperature: float = 0.7
    ai_max_retries: int = 3
    
    # Logging
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings():
    return Settings()


settings = get_settings()
