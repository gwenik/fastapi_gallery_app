"""
Скрипт для инициализации базы данных с тестовыми данными.
Используйте этот скрипт для добавления примеров картин в галерею.
"""
import sys
from pathlib import Path

# Добавляем корневую директорию в путь
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models import Base, Painting
from app.core.config import settings


def init_db():
    """Создает таблицы и добавляет тестовые данные."""
    # Создаем таблицы
    Base.metadata.create_all(bind=engine)
    
    db: Session = SessionLocal()
    try:
        # Проверяем, есть ли уже картины в базе
        existing_count = db.query(Painting).count()
        if existing_count > 0:
            print(f"В базе данных уже есть {existing_count} картин. Пропускаем добавление тестовых данных.")
            return
        
        # Добавляем тестовые картины
        test_paintings = [
            Painting(
                title="Закат над морем",
                artist="Иван Иванов",
                description="Прекрасный закат над спокойным морем. Картина передает атмосферу умиротворения и гармонии природы.",
                image_url="https://images.unsplash.com/photo-1505142468610-359e7d316be0?w=800",
                price=50000.0,
                year=2023,
                technique="Масло",
                dimensions="50x70 см",
                is_available=True
            ),
            Painting(
                title="Городские огни",
                artist="Мария Петрова",
                description="Яркая картина городской жизни в ночное время. Энергия большого города передана через контраст света и тени.",
                image_url="https://images.unsplash.com/photo-1514565131-fce0801e5785?w=800",
                price=75000.0,
                year=2022,
                technique="Акрил",
                dimensions="60x80 см",
                is_available=True
            ),
            Painting(
                title="Лесная тропа",
                artist="Алексей Смирнов",
                description="Уютная тропа в осеннем лесу. Картина наполнена теплыми осенними красками и ощущением покоя.",
                image_url="https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=800",
                price=45000.0,
                year=2023,
                technique="Акварель",
                dimensions="40x60 см",
                is_available=True
            ),
            Painting(
                title="Портрет девушки",
                artist="Елена Козлова",
                description="Выразительный портрет молодой девушки. Художник мастерски передал характер и эмоции модели.",
                image_url="https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=800",
                price=120000.0,
                year=2024,
                technique="Масло",
                dimensions="70x90 см",
                is_available=False
            ),
            Painting(
                title="Абстрактная композиция",
                artist="Дмитрий Волков",
                description="Современная абстрактная работа, сочетающая яркие цвета и динамичные формы. Выражает внутреннюю энергию и свободу творчества.",
                image_url="https://images.unsplash.com/photo-1541961017774-22349e4a1262?w=800",
                price=60000.0,
                year=2023,
                technique="Смешанная техника",
                dimensions="50x50 см",
                is_available=True
            ),
        ]
        
        for painting in test_paintings:
            db.add(painting)
        
        db.commit()
        print(f"Успешно добавлено {len(test_paintings)} картин в базу данных.")
        
    except Exception as e:
        db.rollback()
        print(f"Ошибка при инициализации базы данных: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    print("Инициализация базы данных...")
    print(f"База данных: {settings.DATABASE_URL}")
    init_db()
    print("Готово!")

