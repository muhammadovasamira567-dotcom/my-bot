from aiogram import Router
from aiogram.types import Message
from datetime import datetime
from aiogram.filters.command import Command, CommandStart

router = Router()


@router.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu aleykum, Bot'ga hush kelibsiz")


@router.message(Command("help"))
async def command_help(message: Message):
    await message.answer("Sizga nima yordam bera olaman?")

@router.message(Command("about"))
async def command_about(message: Message):
    print(message.text)
    await message.answer("Samira Muhammadova, 16 yosh")

@router.message(Command("time"))
async def command_time(message: Message):
    now = datetime.now()
    sana = now.strftime("%d.%m.%Y")
    vaqt = now.strftime("%H:%M")
    await message.answer(f"Sana: {sana}\n" f"Vaqt: {vaqt}")
