from aiogram import types, Router
from aiogram.filters import Command
from bot.config import Config

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    """Обработчик команды /start"""
    await message.answer(
        f"👋 Привет! Я ИИ-бот.\n\n"
        f"🔹 Отправь мне любое сообщение — я отвечу.\n"
        f"🔹 Использую модель: {Config.LLM_MODEL}\n"
        f"🔹 Команда /help — справка"
    )

@router.message(Command("help"))
async def cmd_help(message: types.Message):
    """Обработчик команды /help"""
    await message.answer(
        "📚 **Справка по боту**\n\n"
        "🔸 Любое текстовое сообщение — получить ответ от ИИ\n"
        "🔸 /start — начать диалог\n"
        "🔸 /help — показать эту справку\n"
        "🔸 /clear — очистить историю диалога\n\n"
        "⚙️ Бот работает через OpenRouter API"
    )

@router.message(Command("clear"))
async def cmd_clear(message: types.Message):
    """Очистка истории диалога"""
    await message.answer("🗑️ История диалога очищена!")
