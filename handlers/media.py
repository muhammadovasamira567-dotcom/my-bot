from aiogram import Router, F
from aiogram.types import Message

router = Router()

IMAGE = "https://img.magnific.com/free-photo/cheerful-woman-t-shirt-showing-thumb-up-smiling-approve-like-girl-with-short-hair-natural-look-praise-good-work-standing-white-wall_176420-34361.jpg"


@router.message(F.sticker)
async def command_sticker(message: Message):
    await message.answer_sticker("CAACAgIAAxkBAAMTayIifwABQizTSGgWcq-_NhgZvY5aAAINAAPANk8TpPnh9NR4jVM9BA")


@router.message(F.text)
async def get_text(message: Message):
    if message.text[0].isdigit():
        code = eval(message.text)
        await message.answer(f"{message.text}={code}")
    elif message.text == "hi" or message.text == "salom":
        await message.reply("Hi 👋️ nima gap")
    elif message.text == "nima gap":
        await message.reply("nima gap 😅")


@router.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, captoin="Yaxshi rasm")
