import logging
import sys


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s |%(message)s',
    handlers=[
        logging.FileHandler("bot_message_logger.log", mode="a", encoding="utf-8"),
    ]
)



logger = logging.getLogger(__name__)

from functools import wraps


def async_log_function_call(func):
    """Декоратор для асинхронних функцій"""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        msg = f"Відбувся виклик функції '{func.__name__}'"
        logger.info(msg=msg)
        return await func(*args, **kwargs)
    return wrapper

def sync_log_function_call(func):
    """Декоратор для звичайних (синхронних) функцій"""
    @wraps(func)
    def wrapper(*args, **kwargs): # Звичайний def, без async!
        logger = logging.getLogger(__name__)
        logger.info(f"Відбувся виклик функції '{func.__name__}'")
        return func(*args, **kwargs) # Без await!
    return wrapper

msg_logger = logging.getLogger("message_logger")
file_handler = logging.FileHandler("messages_history.log", encoding="utf-8")
formatter = logging.Formatter('%(asctime)s | %(message)s', datefmt="%Y-%m-%d %H:%M:%S")
file_handler.setFormatter(formatter)
msg_logger.addHandler(file_handler)
msg_logger.propagate = False


def user_message_log(func):
    """Декоратор для асинхронних функцій для логування повідомлень"""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        message_text = "No text"
        if args:
            message_obj = args[0]
            message_text = getattr(message_obj, 'text', None) or getattr(message_obj, 'caption', '<Без тексту>')
            
        msg = f"Користувач надіслав повідомлення '{message_text}'"
        msg_logger.info(msg=msg)
        return await func(*args, **kwargs)
    return wrapper