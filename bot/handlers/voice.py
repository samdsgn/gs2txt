"""Обработка голосовых."""
from aiogram import Router, F
from aiogram.types import Message
from bot.services.transcribe import transcribe
from bot.config import MAX_AUDIO_SIZE

router = Router()


@router.message(F.voice)
async def handle_voice(message: Message):
    voice = message.voice
    if voice.file_size and voice.file_size > MAX_AUDIO_SIZE:
        await message.answer("Файл слишком большой (лимит 20 МБ).")
        return
    await message.answer("⏳ Распознаю…")
    file = await message.bot.get_file(voice.file_id)
    buf = await message.bot.download_file(file.file_path)
    audio_bytes = buf.read()
    try:
        text = await transcribe(audio_bytes)
    except Exception as e:
        await message.answer(f"Ошибка распознавания: {e}")
        return
    if not text:
        await message.answer("Не удалось распознать речь.")
        return
    await message.answer(f"📝 {text}")


@router.message(F.audio)
async def handle_audio(message: Message):
    audio = message.audio
    if audio.file_size and audio.file_size > MAX_AUDIO_SIZE:
        await message.answer("Файл слишком большой (лимит 20 МБ).")
        return
    await message.answer("⏳ Распознаю…")
    file = await message.bot.get_file(audio.file_id)
    buf = await message.bot.download_file(file.file_path)
    audio_bytes = buf.read()
    try:
        text = await transcribe(audio_bytes)
    except Exception as e:
        await message.answer(f"Ошибка распознавания: {e}")
        return
    if not text:
        await message.answer("Не удалось распознать речь.")
        return
    await message.answer(f"📝 {text}")
