"""Обработка голосовых, аудио и видеокружочков (личка + группы)."""
from aiogram import Router, F
from aiogram.types import Message
from bot.services.transcribe import transcribe
from bot.config import MAX_AUDIO_SIZE, MAX_DURATION

router = Router()


async def _handle(message: Message, file_id, file_size, duration=None, mime=None):
    if file_size and file_size > MAX_AUDIO_SIZE:
        await message.answer("Файл слишком большой (лимит 20 МБ).")
        return
    if duration and duration > MAX_DURATION:
        await message.answer("Аудио слишком длинное (лимит 3 минуты).")
        return
    if mime and not (mime.startswith("audio/") or mime.startswith("video/")):
        await message.answer("Поддерживаются только аудио и видео файлы.")
        return
    status = await message.answer("⏳ Распознаю…", reply_to_message_id=message.message_id)
    file = await message.bot.get_file(file_id)
    buf = await message.bot.download_file(file.file_path)
    audio_bytes = buf.read()
    try:
        text = await transcribe(audio_bytes)
    except Exception:
        await status.edit_text("Сервис распознавания временно недоступен, попробуйте позже 😔")
        return
    if not text:
        await status.edit_text("Не удалось распознать речь.")
        return
    await status.edit_text(f"📝 {text}")


@router.message(F.voice)
async def handle_voice(message: Message):
    await _handle(message, message.voice.file_id, message.voice.file_size, message.voice.duration)


@router.message(F.audio)
async def handle_audio(message: Message):
    a = message.audio
    await _handle(message, a.file_id, a.file_size, a.duration, a.mime_type)


@router.message(F.video_note)
async def handle_video_note(message: Message):
    vn = message.video_note
    await _handle(message, vn.file_id, vn.file_size, vn.duration)


@router.message(F.video)
async def handle_video(message: Message):
    v = message.video
    await _handle(message, v.file_id, v.file_size, v.duration, v.mime_type)
