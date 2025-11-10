"""
CRUD операции для работы с базой данных.
"""
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from app import models, schemas


def get_painting(db: Session, painting_id: int) -> Optional[models.Painting]:
    """Получить картину по ID."""
    return db.query(models.Painting).filter(models.Painting.id == painting_id).first()


def get_paintings(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    is_available: Optional[bool] = None
) -> List[models.Painting]:
    """Получить список картин с пагинацией."""
    query = db.query(models.Painting)
    
    # Фильтр по доступности
    if is_available is not None:
        query = query.filter(models.Painting.is_available == is_available)
    
    # Сортировка по дате создания (новые первые)
    query = query.order_by(desc(models.Painting.created_at))
    
    return query.offset(skip).limit(limit).all()


def get_paintings_count(
    db: Session,
    is_available: Optional[bool] = None
) -> int:
    """Получить общее количество картин."""
    query = db.query(models.Painting)
    
    if is_available is not None:
        query = query.filter(models.Painting.is_available == is_available)
    
    return query.count()


def create_painting(db: Session, painting: schemas.PaintingCreate) -> models.Painting:
    """Создать новую картину."""
    db_painting = models.Painting(**painting.model_dump())
    db.add(db_painting)
    db.commit()
    db.refresh(db_painting)
    return db_painting


def update_painting(
    db: Session,
    painting_id: int,
    painting_update: schemas.PaintingUpdate
) -> Optional[models.Painting]:
    """Обновить информацию о картине."""
    db_painting = get_painting(db, painting_id)
    if not db_painting:
        return None
    
    update_data = painting_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_painting, field, value)
    
    db.commit()
    db.refresh(db_painting)
    return db_painting


def delete_painting(db: Session, painting_id: int) -> bool:
    """Удалить картину."""
    db_painting = get_painting(db, painting_id)
    if not db_painting:
        return False
    
    db.delete(db_painting)
    db.commit()
    return True


def create_contact_message(
    db: Session,
    message: schemas.ContactMessageCreate,
    painting_title: Optional[str] = None
) -> models.ContactMessage:
    """Создать сообщение обратной связи."""
    db_message = models.ContactMessage(
        name=message.name,
        email=message.email,
        message=message.message,
        painting_id=message.painting_id,
        painting_title=painting_title
    )
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message


def get_contact_messages(
    db: Session,
    skip: int = 0,
    limit: int = 100
) -> List[models.ContactMessage]:
    """Получить список сообщений обратной связи."""
    return db.query(models.ContactMessage)\
        .order_by(desc(models.ContactMessage.created_at))\
        .offset(skip)\
        .limit(limit)\
        .all()

