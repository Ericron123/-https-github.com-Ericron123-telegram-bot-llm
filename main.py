import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from bot.config import Config
from bot.handlers import commands, messages

# Настройка логирования (чтобы видеть ошибки в консоли)
logging.basicConfig(level=logging.INFO)

async def main():
    """Запуск бота"""
    
    # Проверяем, есть ли ключи в .env
    Config.validate()
    
    # Создаем объект бота
    bot = Bot(
        token=Config.TELEGRAM_BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    
    # Создаем диспетчер (управляет сообщениями)
    dp = Dispatcher()
    
    # Подключаем наши обработчики (команды и сообщения)
    dp.include_router(commands.router)
    dp.include_router(messages.router)
    
    print("✅ Бот запущен! Ожидаю сообщений...")
    
    # Запускаем бота в режиме Polling (опрос сервера)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("👋 Бот остановлен")
