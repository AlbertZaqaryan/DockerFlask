FROM python:3.10-slim

# рабочая папка внутри контейнера
WORKDIR /app

# копируем зависимости
COPY requirements.txt .

# установка библиотек
RUN pip install --no-cache-dir -r requirements.txt

# копируем код
COPY . .

# порт flask
EXPOSE 5000

# запуск приложения
CMD ["python", "app.py"]