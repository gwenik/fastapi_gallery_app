# Быстрый старт

## Минимальная настройка для тестирования

### 1. Установите зависимости

```bash
pip install -r requirements.txt
```

### 2. Создайте файл .env

```bash
cp env.example .env
```

Отредактируйте `.env` и установите SQLite для быстрого старта:

```env
DATABASE_URL=sqlite:///./art_gallery.db
```

Остальные настройки можно оставить пустыми для начала (email не будет работать, но приложение запустится).

### 3. Создайте миграции и примените их

```bash
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### 4. Добавьте тестовые данные (опционально)

```bash
python scripts/init_db.py
```

### 5. Запустите приложение

```bash
python run.py
```

или

```bash
uvicorn app.main:app --reload
```

### 6. Откройте в браузере

- Главная страница: http://localhost:8000
- API документация: http://localhost:8000/api/docs
- Health check: http://localhost:8000/health

## Тестирование API

### Получить список картин

```bash
curl http://localhost:8000/api/paintings
```

### Получить картину по ID

```bash
curl http://localhost:8000/api/paintings/1
```

### Добавить картину (админ endpoint)

```bash
curl -X POST "http://localhost:8000/api/admin/paintings" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Тестовая картина",
    "artist": "Тестовый художник",
    "description": "Описание картины",
    "image_url": "https://via.placeholder.com/800",
    "price": 10000,
    "year": 2024,
    "technique": "Масло",
    "dimensions": "50x70 см",
    "is_available": true
  }'
```

### Отправить форму обратной связи

```bash
curl -X POST "http://localhost:8000/api/contact" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Иван Иванов",
    "email": "ivan@example.com",
    "message": "Интересует картина номер 1",
    "painting_id": 1
  }'
```

## Настройка email (опционально)

Для работы формы обратной связи настройте SMTP в `.env`:

```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM_EMAIL=your-email@gmail.com
SMTP_TO_EMAIL=seller-email@gmail.com
```

Для Gmail необходимо создать пароль приложения: https://myaccount.google.com/apppasswords

