"""
Модуль для отправки email уведомлений.
"""
import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional
import logging

from app.core.config import settings

logger = logging.getLogger(__name__)


async def send_email(
    to_email: str,
    subject: str,
    message: str,
    from_email: Optional[str] = None
) -> bool:
    """
    Отправляет email сообщение.
    
    Args:
        to_email: Email получателя
        subject: Тема письма
        message: Текст сообщения
        from_email: Email отправителя (по умолчанию из настроек)
    
    Returns:
        True если письмо отправлено успешно, False в противном случае
    """
    if not settings.SMTP_HOST or not settings.SMTP_USER or not settings.SMTP_PASSWORD:
        logger.warning("Email настройки не сконфигурированы. Письмо не отправлено.")
        return False
    
    from_email = from_email or settings.SMTP_FROM_EMAIL or settings.SMTP_USER
    
    try:
        # Создаем сообщение
        msg = MIMEMultipart()
        msg["From"] = from_email
        msg["To"] = to_email
        msg["Subject"] = subject
        
        # Добавляем текст сообщения
        msg.attach(MIMEText(message, "plain", "utf-8"))
        
        # Отправляем письмо
        await aiosmtplib.send(
            msg,
            hostname=settings.SMTP_HOST,
            port=settings.SMTP_PORT,
            username=settings.SMTP_USER,
            password=settings.SMTP_PASSWORD,
            use_tls=True,
        )
        
        logger.info(f"Email успешно отправлен на {to_email}")
        return True
        
    except Exception as e:
        logger.error(f"Ошибка при отправке email: {str(e)}")
        return False


async def send_contact_form_email(
    name: str,
    email: str,
    message: str,
    painting_title: Optional[str] = None
) -> bool:
    """
    Отправляет email с формой обратной связи.
    
    Args:
        name: Имя отправителя
        email: Email отправителя
        message: Сообщение
        painting_title: Название картины (опционально)
    
    Returns:
        True если письмо отправлено успешно
    """
    if not settings.SMTP_TO_EMAIL:
        logger.warning("SMTP_TO_EMAIL не настроен. Письмо не отправлено.")
        return False
    
    subject = f"Новая заявка с сайта галереи"
    if painting_title:
        subject += f" - {painting_title}"
    
    email_body = f"""
Новая заявка с сайта галереи:

Имя: {name}
Email: {email}
"""
    if painting_title:
        email_body += f"Картина: {painting_title}\n"
    
    email_body += f"""
Сообщение:
{message}

---
Это автоматическое письмо с сайта {settings.PROJECT_NAME}
"""
    
    return await send_email(
        to_email=settings.SMTP_TO_EMAIL,
        subject=subject,
        message=email_body,
        from_email=settings.SMTP_FROM_EMAIL
    )

