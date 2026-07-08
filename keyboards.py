"""
Файл для клавіатури в телеграм чаті
"""

from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
import logging
from decor import sync_log_function_call

logger = logging.getLogger(__name__)

@sync_log_function_call
def create_menu_keyboard():
    """
    Функція для додавання математичної клавіатури в телеграм чаті
    """
    builder = ReplyKeyboardBuilder()
    commands = [
    "додавання",
    "віднімання",
    "множення",
    "ділення",
    "корінь",
    "відсоток",
    "степінь",
    "максимум",
    "мінімум",
    "середнє",
    "історія"
]
    for com in commands:
        builder.add(KeyboardButton(text=com))
    builder.adjust(2)
    return builder.as_markup()

logger.info("Файл імпортовано")