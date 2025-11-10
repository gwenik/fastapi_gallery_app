# 🎨 Галерея картин - FastAPI приложение

Pet-проект для изучения FastAPI и демонстрации навыков backend разработки.

## Описание

Простое веб-приложение-галерея для продажи картин художника. Backend реализован на FastAPI, включает REST API для просмотра картин и форму обратной связи с продавцом.

## Основные возможности

- 📸 Просмотр галереи картин
- 🔍 Просмотр детальной информации о каждой картине
- 📧 Форма обратной связи с продавцом (отправка на email)
- 🔧 Административные endpoints для управления картинами
- 📊 База данных с миграциями Alembic
- ✅ Валидация данных с помощью Pydantic

## Технологии

- **FastAPI** - современный веб-фреймворк для Python
- **SQLAlchemy** - ORM для работы с базой данных
- **Alembic** - миграции базы данных
- **Pydantic** - валидация данных
- **PostgreSQL/SQLite** - база данных
- **Jinja2** - шаблонизатор для HTML
- **aiosmtplib** - асинхронная отправка email

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd fastapi_workshop
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения

Создайте файл `.env` на основе `env.example`:

```bash
cp env.example .env
```

Отредактируйте `.env` и укажите настройки базы данных и email:

```env
DATABASE_URL=postgresql://user:password@localhost/art_gallery
# или для разработки
DATABASE_URL=sqlite:///./art_gallery.db

SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM_EMAIL=your-email@gmail.com
SMTP_TO_EMAIL=seller-email@gmail.com
```

### 5. Настройка базы данных

Alembic уже настроен в проекте. Создайте миграции и примените их:

```bash
# Создание первой миграции
alembic revision --autogenerate -m "Initial migration"

# Применение миграций
alembic upgrade head
```

**Примечание:** Если вы используете SQLite для разработки, файл базы данных будет создан автоматически при первом запуске миграций.

### 6. Инициализация базы данных (опционально)

Для добавления тестовых данных выполните:

```bash
python scripts/init_db.py
```

### 7. Запуск приложения

Вариант 1: Через uvicorn напрямую
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Вариант 2: Через скрипт run.py
```bash
python run.py
```

Приложение будет доступно по адресу: http://localhost:8000

## API Endpoints

### Публичные endpoints

- `GET /api/paintings` - получить список картин
  - Параметры: `skip`, `limit`, `is_available`
- `GET /api/paintings/{id}` - получить информацию о картине
- `POST /api/contact` - отправить форму обратной связи

### Административные endpoints

- `POST /api/admin/paintings` - создать картину
- `PUT /api/admin/paintings/{id}` - обновить картину
- `DELETE /api/admin/paintings/{id}` - удалить картину

### Документация API

После запуска приложения документация доступна по адресам:
- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

## Структура проекта

```
fastapi_workshop/
├── app/
│   ├── __init__.py
│   ├── main.py              # Главный файл приложения
│   ├── database.py          # Настройка БД
│   ├── models.py            # SQLAlchemy модели
│   ├── schemas.py           # Pydantic схемы
│   ├── crud.py              # CRUD операции
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py        # API endpoints
│   └── core/
│       ├── __init__.py
│       ├── config.py        # Конфигурация
│       └── email.py         # Отправка email
├── alembic/                 # Миграции БД
│   ├── versions/            # Файлы миграций
│   ├── env.py               # Конфигурация Alembic
│   └── script.py.mako       # Шаблон миграций
├── scripts/
│   ├── __init__.py
│   └── init_db.py           # Скрипт инициализации БД
├── static/                  # Статические файлы
│   ├── css/
│   │   └── style.css        # Стили
│   └── js/
│       ├── main.js          # JS для главной страницы
│       └── painting.js      # JS для страницы картины
├── templates/               # HTML шаблоны
│   ├── index.html           # Главная страница
│   └── painting.html        # Страница картины
├── requirements.txt         # Зависимости
├── alembic.ini              # Конфигурация Alembic
├── env.example              # Пример переменных окружения
├── run.py                   # Скрипт запуска приложения
├── .gitignore              # Игнорируемые файлы
└── README.md               # Документация
```

## Добавление картин

Вы можете добавить картины через административные endpoints или напрямую в базу данных.

Пример через API:

```bash
curl -X POST "http://localhost:8000/api/admin/paintings" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Закат над морем",
    "artist": "Иван Иванов",
    "description": "Прекрасный закат над морем",
    "image_url": "https://example.com/image.jpg",
    "price": 50000,
    "year": 2023,
    "technique": "Масло",
    "dimensions": "50x70 см",
    "is_available": true
  }'
```

## Настройка email

Для отправки email через Gmail:

1. Включите двухфакторную аутентификацию в вашем Google аккаунте
2. Создайте пароль приложения: https://myaccount.google.com/apppasswords
3. Используйте этот пароль в `SMTP_PASSWORD`

## Разработка

### Создание новых миграций

```bash
alembic revision --autogenerate -m "Описание изменений"
alembic upgrade head
```

### Откат миграций

```bash
alembic downgrade -1
```

## Особенности реализации

- ✅ **Чистая архитектура**: Разделение на слои (models, schemas, crud, api)
- ✅ **Валидация данных**: Использование Pydantic для валидации входных и выходных данных
- ✅ **Миграции БД**: Alembic для управления схемой базы данных
- ✅ **Асинхронность**: Асинхронная отправка email через aiosmtplib
- ✅ **Документация API**: Автоматическая документация через Swagger UI и ReDoc
- ✅ **Обработка ошибок**: Корректная обработка ошибок с HTTP статус-кодами
- ✅ **Логирование**: Настроено логирование для отслеживания работы приложения
- ✅ **Конфигурация**: Управление настройками через переменные окружения

## Примечания

- Для работы формы обратной связи необходимо настроить SMTP сервер
- Административные endpoints не защищены авторизацией (для pet-проекта)
- В продакшене рекомендуется добавить авторизацию, rate limiting и другие меры безопасности

## Лицензия

Этот проект создан в образовательных целях.

## Автор

Pet-проект для изучения FastAPI и трудоустройства в будущем от gwenik.

