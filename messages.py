from aiogram import types, Router
from bot.services.llm_service import LLMService

router = Router()
llm_service = LLMService()

# Простое хранилище истории (словарь: ID пользователя -> список сообщений)
user_histories: dict[int, list] = {}

@router.message()
async def handle_text_message(message: types.Message):
    """Обработка текстовых сообщений от пользователя"""
    
    # Реагируем только на текст и если это не команда (не начинается с /)
    if message.text and not message.text.startswith('/'):
        
        # Показываем "печатает..."
        await message.bot.send_chat_action(chat_id=message.chat.id, action="typing")
        
        user_id = message.from_user.id
        user_message = message.text
        
        # Получаем историю этого пользователя (или пустой список, если первый раз)
        history = user_histories.get(user_id, [])
        
        # Запрашиваем ответ у LLM
        response_text = await llm_service.get_response(user_message, history)
        
        # Отправляем ответ пользователю
        await message.answer(response_text)
        
        # Обновляем историю: добавляем вопрос и ответ
        history.append({"role": "user", "content": user_message})
        history.append({"role": "assistant", "content": response_text})
        
        # Сохраняем обновленную историю (храним только последние 20 сообщений, чтобы не забивать память)
        user_histories[user_id] = history[-20:]
