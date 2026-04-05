import aiohttp
from bot.config import Config

class LLMService:
    """Сервис для работы с LLM через OpenRouter API"""
    
    def __init__(self):
        self.api_key = Config.OPENROUTER_API_KEY
        self.api_url = Config.OPENROUTER_API_URL
        self.model = Config.LLM_MODEL
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com",
            "X-Title": "Telegram Bot Lab"
        }
    
    async def get_response(self, user_message: str, history: list = None) -> str:
        """
        Получает ответ от LLM
        
        Args:
            user_message: Сообщение пользователя
            history: История диалога (список сообщений)
        
        Returns:
            str: Ответ от модели
        """
        # Формируем сообщения для API
        messages = []
        
        # Системное сообщение (инструкция для бота)
        messages.append({
            "role": "system",
            "content": "Ты полезный ассистент в Telegram. Отвечай кратко и по делу."
        })
        
        # Добавляем историю диалога (если есть)
        if history:
            messages.extend(history[-10:])  # Последние 10 сообщений
        
        # Добавляем текущее сообщение пользователя
        messages.append({"role": "user", "content": user_message})
        
        # Тело запроса
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": 1000,
            "temperature": 0.7
        }
        
        async with aiohttp.ClientSession() as session:
            try:
                async with session.post(
                    f"{self.api_url}/chat/completions",
                    headers=self.headers,
                    json=payload
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data["choices"][0]["message"]["content"].strip()
                    else:
                        error_text = await response.text()
                        return f"⚠️ Ошибка API ({response.status})"
                        
            except Exception as e:
                return f"❌ Ошибка соединения: {str(e)}"
