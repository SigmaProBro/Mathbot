"""
Файл для оголошення команд
"""

from aiogram.filters import Command
from aiogram.types.bot_command import BotCommand
import logging

logger = logging.getLogger(__name__)

START = "start"
HELP = "help"
ABOUT = "about"

COMMAND_START = Command(START)
COMMAND_HELP = Command(HELP)
COMMAND_ABOUT = Command(ABOUT)

BOT_COMMAND_START = BotCommand(command=START, description="Запустити калькулятор")
BOT_COMMAND_HELP = BotCommand(command=HELP, description="Як рахувати числа")
BOT_COMMAND_ABOUT = BotCommand(command=ABOUT, description="Про цей бот")


Commands = (BOT_COMMAND_START, BOT_COMMAND_HELP, BOT_COMMAND_ABOUT)

logger.info("Файл імпортовано")
