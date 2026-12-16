import os
import asyncio
import logging

from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from datetime import datetime

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()

IMAGE = "https://img.magnific.com/free-photo/cheerful-woman-t-shirt-showing-thumb-up-smiling-approve-like-girl-with-short-hair-natural-look-praise-good-work-standing-white-wall_176420-34361.jpg"


@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu aleykum, Bot'ga hush kelibsiz")


@dp.message(Command("help"))
async def command_help(message: Message):
    await message.answer("Sizga nima yordam bera olaman?")


# @dp.message(F.text)
# async def get_text(message: Message):
#     if message.text == "hi" or message.text == "salom":
#         await message.reply("Hi ✋ nima gap")
#     elif message.text == "nima gap":
#         await message.reply("nima gap 😅")
#     else:
#         await message.reply("🫠")

@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, captoin="Yaxshi rasm")

@dp.message(Command("about"))
async def command_about(message: Message):
    print(message.text)
    await message.answer("Samira Muhammadova, 16 yosh")

@dp.message(Command("time"))
async def command_about(message: Message):
    now = datetime.now()
    sana = now.strftime("%d.%m.%Y")
    vaqt = now.strftime("%H:%M")
    await message.answer(f"Sana: {sana}\n" f"Vaqt: {vaqt}")


@dp.message(F.text)
async def get_text(message: Message):
    if message.text == "Salom":
        await message.reply("Va aleykum assalom!")



async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
