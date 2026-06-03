import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Бот работает на Railway ✔")

@dp.message(Command("match"))
async def match(message: Message):
    text = message.text.replace("/match", "").strip()
    await message.answer(f"{text}\nП1 50% / Х 25% / П2 25%")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())