# Образ для FastAPI-агента (урок 1).
# Сборка: docker build -t agent-api -f Dockerfile .
# Запуск: docker run -p 8000:8000 agent-api
# Ollama в контейнере нет — для продакшена нужен Ollama на хосте или в отдельном контейнере.

FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY lesson_01_fastapi_agent.py .

EXPOSE 8000
CMD ["uvicorn", "lesson_01_fastapi_agent:app", "--host", "0.0.0.0", "--port", "8000"]
