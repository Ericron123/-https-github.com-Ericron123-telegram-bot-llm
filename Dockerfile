# 1. Используем легкий образ Python 3.13
FROM python:3.13-slim

# 2. Создаем рабочую папку внутри контейнера
WORKDIR /app

# 3. Копируем файл зависимостей
COPY requirements.txt .

# 4. Устанавливаем библиотеки из requirements.txt
# --no-cache-dir экономит место в образе
RUN pip install --no-cache-dir -r requirements.txt

# 5. Копируем весь наш код (папку bot) внутрь контейнера
COPY bot/ ./bot/

# 6. Переменная окружения, чтобы логи выводились сразу (без задержки)
ENV PYTHONUNBUFFERED=1

# 7. Команда, которая запустится при старте контейнера
CMD ["python", "-m", "bot.main"]