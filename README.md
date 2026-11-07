# gs2txt

![avatar](assets/avatar.jpg)

Telegram-бот: переводит голосовые сообщения в текст. MVP, лёгкий (транскрибация через Hugging Face Inference API, Whisper).

![no avatar](https://img.shields.io/badge/telegram-bot-blue)

## Функции
- Приём голосовых и аудио-файлов (до 20 МБ)
- Транскрибация через Hugging Face (Whisper large-v3)
- Ответ текстом
- Анти-спам (rate-limit)

## Стек
Python 3.12, aiogram 3, aiohttp, Docker.

## Запуск
```bash
docker compose up -d --build
```

Бот: @gs2txt_bot (заменить)
