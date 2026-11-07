"""Старт."""
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

router = Router()

KB = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="❓ Помощь")]],
    resize_keyboard=True,
)


@router.message(CommandStart())
async def cmd_start(message: Message):
    name = message.from_user.username
    greet = f"@{name}" if name else (message.from_user.first_name or "друг")
    await message.answer(
        f"👋 Привет, {greet}! Отправь мне голосовое или кружочек — я переведу его в текст 😉",
        reply_markup=KB,
    )


@router.message(F.text == "❓ Помощь")
@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "Просто отправь голосовое сообщение — я верну текст.\n"
        "Лимит размера файла: 20 МБ."
    )
