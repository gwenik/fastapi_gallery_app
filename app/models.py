"""
Модели базы данных для галереи картин.
"""
from sqlalchemy import Column, Integer, String, Text, Float, DateTime, Boolean
from sqlalchemy.sql import func
from app.database import Base


class Painting(Base):
    """Модель картины."""
    
    __tablename__ = "paintings"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    artist = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    image_url = Column(String(500), nullable=False)
    price = Column(Float, nullable=True)  # Цена в рублях, может быть None если не продается
    year = Column(Integer, nullable=True)  # Год создания
    technique = Column(String(100), nullable=True)  # Техника (масло, акварель и т.д.)
    dimensions = Column(String(50), nullable=True)  # Размеры (например, "50x70 см")
    is_available = Column(Boolean, default=True, nullable=False)  # Доступна ли для покупки
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class ContactMessage(Base):
    """Модель сообщения из формы обратной связи."""
    
    __tablename__ = "contact_messages"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, index=True)
    message = Column(Text, nullable=False)
    painting_id = Column(Integer, nullable=True)  # ID картины, если сообщение связано с ней
    painting_title = Column(String(200), nullable=True)  # Название картины для истории
    is_read = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

