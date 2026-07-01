import asyncio
import os
import random

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

predictions = [
    "Звезды говорят — определенно ДА! (Но это не точно)",
    "Мой хрустальный шар видит явное НЕТ.",
    "Туманно... Спроси еще раз позже.",
    "Все знаки указывают на ДА!",
    "Даже не думай об этом. Ответ — НЕТ.",
]

@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer(
        "Привет! Я вижу твое будущее. Задай мне любой вопрос, "
        "на который можно ответить \"Да\" или \"Нет\", а потом введи команду /predict"
    )

@dp.message(Command("predict"))
async def predict_command(message: types.Message):
    await message.answer(random.choice(predictions))

@dp.message()
async def fallback(message: types.Message):
    await message.answer(
        "Хм, это не похоже на вопрос. Напиши /predict, чтобы узнать судьбу!"
    )

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())