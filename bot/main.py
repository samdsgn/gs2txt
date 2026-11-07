"""Точка входа."""
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from bot.config import BOT_TOKEN
from bot.handlers import start, voice
from bot.middlewares.rate_limit import RateLimitMiddleware

os.makedirs("logs", exist_ok=True)
logging.basicConfig(level=logging.INFO, handlers=[logging.StreamHandler()])

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(start.router)
    dp.include_router(voice.router)
    dp.message.middleware(RateLimitMiddleware())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
