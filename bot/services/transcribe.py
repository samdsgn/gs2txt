"""Транскрибация через Google Speech Recognition (бесплатно)."""
import io
import logging

import speech_recognition as sr
from pydub import AudioSegment

logger = logging.getLogger("gs2txt")


def _to_wav(audio_bytes: bytes) -> bytes:
    audio = AudioSegment.from_file(io.BytesIO(audio_bytes))
    buf = io.BytesIO()
    audio.export(buf, format="wav")
    return buf.getvalue()


def transcribe_sync(audio_bytes: bytes) -> str:
    wav_bytes = _to_wav(audio_bytes)
    recognizer = sr.Recognizer()
    with sr.AudioFile(io.BytesIO(wav_bytes)) as source:
        audio = recognizer.record(source)
    try:
        return recognizer.recognize_google(audio, language="ru-RU")
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        raise RuntimeError(f"Google STT недоступен: {e}")


async def transcribe(audio_bytes: bytes) -> str:
    import asyncio
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, transcribe_sync, audio_bytes)
