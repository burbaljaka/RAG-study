"""
Урок 1: первый вызов LLM через Ollama и LangChain.

Перед запуском:
  - Ollama установлен и запущен (ollama serve)
  - Модель скачана: ollama pull llama3.2:3b (или другая)
  - Установлен пакет: pip install langchain-ollama
"""

from langchain_ollama import ChatOllama

MODEL = "llama3.2:3b"  # поменяй на mistral:7b или llama3.2:8b, если нужно


def main() -> None:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    question = "Что такое RAG с точки зрения использования нейроагентов? Ответь в одном предложении."
    print(f"Вопрос: {question}\n")
    response = llm.invoke(question)
    print(f"Ответ: {response.content}")


if __name__ == "__main__":
    main()
