import asyncio
import logging

from config import BOT_TOKEN
from aiogram import Bot, Dispatcher
from handlers import start, media

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_routers(
        start.router,
        media.router
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
