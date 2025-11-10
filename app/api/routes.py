"""
API endpoints для галереи картин.
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional
import logging

from app import crud, schemas
from app.database import get_db
from app.core.email import send_contact_form_email

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/paintings", response_model=schemas.PaintingListResponse)
def get_paintings(
    skip: int = Query(0, ge=0, description="Количество записей для пропуска"),
    limit: int = Query(100, ge=1, le=100, description="Максимальное количество записей"),
    is_available: Optional[bool] = Query(None, description="Фильтр по доступности"),
    db: Session = Depends(get_db)
):
    """
    Получить список картин с пагинацией.
    
    - **skip**: количество записей для пропуска (для пагинации)
    - **limit**: максимальное количество записей (максимум 100)
    - **is_available**: фильтр по доступности (true/false)
    """
    paintings = crud.get_paintings(db, skip=skip, limit=limit, is_available=is_available)
    total = crud.get_paintings_count(db, is_available=is_available)
    
    return {
        "paintings": paintings,
        "total": total
    }


@router.get("/paintings/{painting_id}", response_model=schemas.PaintingResponse)
def get_painting(painting_id: int, db: Session = Depends(get_db)):
    """
    Получить информацию о конкретной картине по ID.
    """
    painting = crud.get_painting(db, painting_id=painting_id)
    if painting is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Картина с ID {painting_id} не найдена"
        )
    return painting


@router.post("/contact", response_model=schemas.MessageResponse, status_code=status.HTTP_201_CREATED)
async def create_contact_message(
    message: schemas.ContactMessageCreate,
    db: Session = Depends(get_db)
):
    """
    Отправить сообщение обратной связи.
    
    Сообщение сохраняется в базе данных и отправляется на email продавца.
    """
    # Получаем информацию о картине, если указан painting_id
    painting_title = None
    if message.painting_id:
        painting = crud.get_painting(db, message.painting_id)
        if painting:
            painting_title = painting.title
    
    # Сохраняем сообщение в базу данных
    db_message = crud.create_contact_message(
        db,
        message=message,
        painting_title=painting_title
    )
    
    # Отправляем email (в фоне, не блокируем ответ)
    try:
        await send_contact_form_email(
            name=message.name,
            email=message.email,
            message=message.message,
            painting_title=painting_title
        )
    except Exception as e:
        # Логируем ошибку, но не прерываем процесс
        logger.error(f"Ошибка при отправке email: {str(e)}")
    
    return {
        "message": "Ваше сообщение успешно отправлено. Мы свяжемся с вами в ближайшее время.",
        "success": True
    }


# Административные endpoints (для управления картинами)
# В реальном проекте здесь была бы авторизация

@router.post("/admin/paintings", response_model=schemas.PaintingResponse, status_code=status.HTTP_201_CREATED)
def create_painting(
    painting: schemas.PaintingCreate,
    db: Session = Depends(get_db)
):
    """
    Создать новую картину (административный endpoint).
    """
    return crud.create_painting(db=db, painting=painting)


@router.put("/admin/paintings/{painting_id}", response_model=schemas.PaintingResponse)
def update_painting(
    painting_id: int,
    painting_update: schemas.PaintingUpdate,
    db: Session = Depends(get_db)
):
    """
    Обновить информацию о картине (административный endpoint).
    """
    db_painting = crud.update_painting(db, painting_id, painting_update)
    if db_painting is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Картина с ID {painting_id} не найдена"
        )
    return db_painting


@router.delete("/admin/paintings/{painting_id}", response_model=schemas.MessageResponse)
def delete_painting(painting_id: int, db: Session = Depends(get_db)):
    """
    Удалить картину (административный endpoint).
    """
    success = crud.delete_painting(db, painting_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Картина с ID {painting_id} не найдена"
        )
    return {
        "message": f"Картина с ID {painting_id} успешно удалена",
        "success": True
    }

