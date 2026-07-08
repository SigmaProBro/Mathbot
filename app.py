"""
Основний файл
"""

import logging
import sys
import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from keyboards import create_menu_keyboard
from decor import async_log_function_call
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN=os.getenv("TOKEN")


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(filename)s | %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("bot_logger.log", mode="w", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

dp = Dispatcher()

history = []

"""
Обробка команди /start
"""


@dp.message(CommandStart())
@async_log_function_call
async def command_start_handler(message: Message) -> None:
    logger.info("Користувач запустив бота")
    await message.answer(
        f"Привіт, {message.from_user.full_name}.\n"
        "Пиши дію і числа.\n"
        "Наприклад: додавання 5 10 або корінь 49",
        reply_markup=create_menu_keyboard()
    )


"""
Обробка команди /help
"""


@dp.message(Command("help"))
@async_log_function_call
async def command_help_handler(message: Message) -> None:
    logger.info("Користувач відкрив help")
    await message.answer(
        "Як користуватись:\n\n"
        "Формат: [дія] [числа]\n"
        "додавання 5 10\n"
        "множення 2 3 4\n"
        "корінь 49"
    )


"""
Обробка команди /about
"""

@dp.message(Command("about"))
@async_log_function_call
async def command_about_handler(message: Message) -> None:
    logger.info("Користувач відкрив about")
    await message.answer("Простий калькулятор на aiogram.")


"""
Підказка для знаходження кореня
"""

@dp.message(F.text == "корінь")
@async_log_function_call
async def sqrt_hint(message: Message) -> None:
    await message.answer("Формат:\nкорінь число")


"""
Виведення історії обчислень
"""


@dp.message(F.text.lower() == "історія")
@async_log_function_call
async def history_handler(message: Message):
    if not history:
        await message.answer("Історія порожня.")
        return

    text = "Історія:\n"

    for item in history:
        text += item + "\n"

    await message.answer(text)






@dp.message()
@async_log_function_call
async def calculate_handler(message: Message) -> None:
    """
 Обробка математичних обчислень
      """
    logger.info("Отримано повідомлення")

    if not message.text:
        return

    text = message.text.lower()
    elements = text.split()
    action = elements[0]

    if action in [
    "історія",
    "допомога",
    "старт",
    "про",
    ]:
       return

    history.append(message.text)

    if action not in [
        "додавання", "віднімання", "множення", "ділення",
        "корінь", "відсоток", "степінь",
        "максимум", "мінімум", "середнє", "секрет"
    ]:
        await message.answer("Невідома дія")
        return

    if action == "корінь":
        if len(elements) != 2:
            await message.answer("Формат: корінь число")
            return
    

        try:
            num = float(elements[1])

            if num < 0:
                await message.answer("Помилка: корінь з від'ємного числа")
                return

            await message.answer(str(num ** 0.5))

        except ValueError:
            await message.answer("Помилка: введіть число")

        return

    if len(elements) < 3:
        await message.answer("Потрібно мінімум 2 числа")
        return

    try:
        nums = list(map(float, elements[1:]))

        if action == "додавання":
            await message.answer(str(sum(nums)))

        elif action == "віднімання":
            result = nums[0]
            for n in nums[1:]:
                result -= n
            await message.answer(str(result))

        elif action == "множення":
            result = 1
            for n in nums:
                result *= n
            await message.answer(str(result))

        elif action == "ділення":
            result = nums[0]
            for n in nums[1:]:
                if n == 0:
                    await message.answer("Помилка: ділення на 0")
                    return
                result /= n
            await message.answer(str(result))

        elif action == "відсоток":
            await message.answer(str((nums[0] / 100) * nums[1]))

        elif action == "степінь":
            result = nums[0]
            for n in nums[1:]:
                result **= n
            await message.answer(str(result))

        elif action == "максимум":
            await message.answer(str(max(nums)))

        elif action == "мінімум":
            await message.answer(str(min(nums)))

        elif action == "середнє":
            await message.answer(str(sum(nums) / len(nums)))

        if action == "секрет":
            await message.answer("EREN YEAGER,\n 12 танго,\n первый скил и третий, \n" 
            "дружба, не обязана быть тёплой. P.S.Lich(dota2), \n"+"Не фиксите снепку, я тиры апаю")

    except ValueError:
        await message.answer("Помилка: введіть правильні числа")




"""
Запуск телеграм-бота
"""

async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())