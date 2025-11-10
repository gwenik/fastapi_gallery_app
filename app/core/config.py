"""
Конфигурация приложения.
Используем переменные окружения для настроек.
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Настройки приложения."""
    
    # Основные настройки
    PROJECT_NAME: str = "Art Gallery"
    PROJECT_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # База данных
    DATABASE_URL: str = "postgresql://user:password@localhost/art_gallery"
    # Для разработки можно использовать SQLite
    # DATABASE_URL: str = "sqlite:///./art_gallery.db"
    
    # Email настройки
    SMTP_HOST: Optional[str] = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: Optional[str] = None
    SMTP_PASSWORD: Optional[str] = None
    SMTP_FROM_EMAIL: Optional[str] = None
    SMTP_TO_EMAIL: Optional[str] = None  # Email продавца для получения заявок
    
    # Настройки приложения
    SECRET_KEY: str = "your-secret-key-change-in-production"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

