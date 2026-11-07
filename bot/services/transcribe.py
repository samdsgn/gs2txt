"""Транскрибация через Hugging Face Inference API (Whisper)."""
import aiohttp
from bot.config import HF_TOKEN, HF_MODEL

HF_URL = f"https://api-inference.huggingface.co/models/{HF_MODEL}"


async def transcribe(audio_bytes: bytes) -> str:
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    async with aiohttp.ClientSession() as session:
        async with session.post(HF_URL, headers=headers, data=audio_bytes,
                                timeout=aiohttp.ClientTimeout(total=120)) as resp:
            if resp.status != 200:
                text = await resp.text()
                raise RuntimeError(f"HF API {resp.status}: {text[:200]}")
            data = await resp.json()
    if isinstance(data, dict) and "text" in data:
        return data["text"].strip()
    if isinstance(data, list) and data and "text" in data[0]:
        return data[0]["text"].strip()
    return ""
