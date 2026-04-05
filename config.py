import os
from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

class Config:
    """Хранит все настройки бота"""
    
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_API_URL = "https://openrouter.ai/api/v1"
    LLM_MODEL = os.getenv("LLM_MODEL", "google/gemini-2.0-flash-exp:free")
    
    @classmethod
    def validate(cls):
        """Проверяет, что ключи не пустые"""
        if not cls.TELEGRAM_BOT_TOKEN:
            raise ValueError("❌ В .env не указан TELEGRAM_BOT_TOKEN")
        if not cls.OPENROUTER_API_KEY:
            raise ValueError("❌ В .env не указан OPENROUTER_API_KEY")
        return True
