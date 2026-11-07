"""Обработка голосовых, аудио и видеокружочков."""
from aiogram import Router, F
from aiogram.types import Message
from bot.services.transcribe import transcribe
from bot.config import MAX_AUDIO_SIZE

router = Router()


async def _handle(message, file_id, file_size):
    if file_size and file_size > MAX_AUDIO_SIZE:
        await message.answer("Файл слишком большой (лимит 20 МБ).")
        return
    await message.answer("⏳ Распознаю…")
    file = await message.bot.get_file(file_id)
    buf = await message.bot.download_file(file.file_path)
    audio_bytes = buf.read()
    try:
        text = await transcribe(audio_bytes)
    except Exception:
        await message.answer("Сервис распознавания временно недоступен, попробуйте позже 😔")
        return
    if not text:
        await message.answer("Не удалось распознать речь.")
        return
    await message.answer(f"📝 {text}")


@router.message(F.voice)
async def handle_voice(message: Message):
    await _handle(message, message.voice.file_id, message.voice.file_size)


@router.message(F.audio)
async def handle_audio(message: Message):
    await _handle(message, message.audio.file_id, message.audio.file_size)


@router.message(F.video_note)
async def handle_video_note(message: Message):
    vn = message.video_note
    await _handle(message, vn.file_id, vn.file_size)


@router.message(F.video)
async def handle_video(message: Message):
    v = message.video
    await _handle(message, v.file_id, v.file_size)
