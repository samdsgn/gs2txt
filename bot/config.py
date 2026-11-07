"""Конфигурация."""
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
HF_TOKEN = os.getenv("HF_TOKEN", "")
HF_MODEL = "openai/whisper-large-v3"
MAX_AUDIO_SIZE = 20 * 1024 * 1024  # 20 MB
MAX_DURATION = 180  # 3 минуты
