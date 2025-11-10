"""
Pydantic схемы для валидации данных.
"""
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
from datetime import datetime


class PaintingBase(BaseModel):
    """Базовая схема картины."""
    title: str = Field(..., min_length=1, max_length=200, description="Название картины")
    artist: str = Field(..., min_length=1, max_length=100, description="Имя художника")
    description: Optional[str] = Field(None, description="Описание картины")
    image_url: str = Field(..., min_length=1, max_length=500, description="URL изображения")
    price: Optional[float] = Field(None, ge=0, description="Цена в рублях")
    year: Optional[int] = Field(None, ge=1000, le=2100, description="Год создания")
    technique: Optional[str] = Field(None, max_length=100, description="Техника исполнения")
    dimensions: Optional[str] = Field(None, max_length=50, description="Размеры картины")
    is_available: bool = Field(True, description="Доступна ли для покупки")


class PaintingCreate(PaintingBase):
    """Схема для создания картины."""
    pass


class PaintingUpdate(BaseModel):
    """Схема для обновления картины."""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    artist: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    image_url: Optional[str] = Field(None, min_length=1, max_length=500)
    price: Optional[float] = Field(None, ge=0)
    year: Optional[int] = Field(None, ge=1000, le=2100)
    technique: Optional[str] = Field(None, max_length=100)
    dimensions: Optional[str] = Field(None, max_length=50)
    is_available: Optional[bool] = None


class PaintingResponse(PaintingBase):
    """Схема для ответа с картиной."""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)


class PaintingListResponse(BaseModel):
    """Схема для списка картин."""
    paintings: list[PaintingResponse]
    total: int


class ContactMessageCreate(BaseModel):
    """Схема для создания сообщения обратной связи."""
    name: str = Field(..., min_length=1, max_length=100, description="Имя отправителя")
    email: EmailStr = Field(..., description="Email отправителя")
    message: str = Field(..., min_length=10, max_length=2000, description="Сообщение")
    painting_id: Optional[int] = Field(None, description="ID картины, если сообщение связано с ней")


class ContactMessageResponse(BaseModel):
    """Схема для ответа с сообщением."""
    id: int
    name: str
    email: str
    message: str
    painting_id: Optional[int] = None
    painting_title: Optional[str] = None
    is_read: bool
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    """Схема для простых ответов API."""
    message: str
    success: bool = True

