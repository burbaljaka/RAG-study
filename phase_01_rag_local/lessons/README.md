# Уроки фазы 1: RAG и локальные модели

Пошаговые уроки с командами и готовыми скриптами. Каждый урок — отдельный файл; скрипты лежат в папке **scripts/**.

| Урок | Файл | Что делаешь |
|------|------|-------------|
| 1 | [lesson_01_ollama.md](lesson_01_ollama.md) | Установка Ollama, первый вызов LLM из Python |
| 2 | [lesson_02_embeddings_chroma.md](lesson_02_embeddings_chroma.md) | Эмбеддинги (sentence-transformers) и поиск в Chroma |
| 3 | [lesson_03_chunking.md](lesson_03_chunking.md) | Разбиение текста на чанки (LangChain) |
| 4 | [lesson_04_full_rag.md](lesson_04_full_rag.md) | Полный RAG: документы → чанки → Chroma → Ollama |
| 5 | [lesson_05_retrieval_tricks.md](lesson_05_retrieval_tricks.md) | Reranker и MMR (по желанию) |
| 6 | [lesson_06_eval.md](lesson_06_eval.md) | Оценка RAG: тест-набор и метрики |

**Зависимости (один раз):**

```bash
cd scripts
pip install -r requirements.txt
```

(Ollama устанавливается отдельно — см. урок 1.)

**Как заниматься:** иди по порядку. В каждом уроке сначала выполняй команды в терминале, потом запускай скрипты из `scripts/`. Итоговый проект можно собирать в `../projects/`.
