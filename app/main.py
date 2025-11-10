"""
Главный файл FastAPI приложения.
"""
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import logging
from pathlib import Path

from app.core.config import settings
from app.database import engine, Base
from app.api import routes

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Получаем корневую директорию проекта
BASE_DIR = Path(__file__).parent.parent

# Создаем таблицы в базе данных (для разработки)
# В продакшене используем миграции Alembic
# Base.metadata.create_all(bind=engine)

# Создаем приложение FastAPI
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="Галерея картин художника - простой backend API",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Подключаем статические файлы и шаблоны
static_dir = BASE_DIR / "static"
templates_dir = BASE_DIR / "templates"

app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")
templates = Jinja2Templates(directory=str(templates_dir))

# Подключаем роуты API
app.include_router(routes.router, prefix="/api", tags=["api"])


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Главная страница галереи."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/painting/{painting_id}", response_class=HTMLResponse)
async def read_painting(request: Request, painting_id: int):
    """Страница отдельной картины."""
    return templates.TemplateResponse("painting.html", {
        "request": request,
        "painting_id": painting_id
    })


@app.get("/health")
async def health_check():
    """Проверка здоровья приложения."""
    return {
        "status": "healthy",
        "project": settings.PROJECT_NAME,
        "version": settings.PROJECT_VERSION
    }


@app.on_event("startup")
async def startup_event():
    """События при запуске приложения."""
    logger.info(f"Запуск приложения {settings.PROJECT_NAME} v{settings.PROJECT_VERSION}")


@app.on_event("shutdown")
async def shutdown_event():
    """События при остановке приложения."""
    logger.info("Остановка приложения")

