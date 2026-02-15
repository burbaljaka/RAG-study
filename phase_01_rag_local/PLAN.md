# План фазы 1: RAG и локальные модели (по неделям)

**Ориентир:** 2 ч/день, 4–8 недель. Все ссылки проверены на работоспособность.

---

## Неделя 1: Ollama и локальный LLM

**Цель:** поставить Ollama, запустить несколько моделей, понять разницу размеров и как вызывать модель из Python.

### Шаги

1. Установить Ollama на свою ОС.
2. Скачать и запустить 2–3 модели разного размера (например 3B, 8B).
3. Вызвать модель из Python через HTTP API или через `langchain-ollama`.
4. Кратко зафиксировать: какая модель сколько весит, как быстро отвечает, хватает ли 8B для простых вопросов.

### Ссылки

| Ресурс | URL | Зачем |
|--------|-----|--------|
| Ollama — главная документация | https://docs.ollama.com/ | Обзор возможностей, навигация по разделам |
| Ollama — Quickstart | https://docs.ollama.com/quickstart | Быстрый старт: первая модель, базовые команды |
| Ollama — скачать | https://ollama.com/download | Установщики для macOS, Windows, Linux |
| Ollama — Linux (установка) | https://docs.ollama.com/linux | Установка на Linux |
| Ollama — Docker | https://docs.ollama.com/docker | Запуск Ollama в Docker |
| Ollama — API | https://docs.ollama.com/api/introduction | HTTP API для вызова моделей |
| LangChain + ChatOllama | https://python.langchain.com/docs/integrations/chat/ollama/ | Использование Ollama как chat-модели в LangChain |
| Официальная Python-библиотека Ollama | https://github.com/ollama/ollama-python | Прямые вызовы из Python без LangChain |

### Итог недели

- Ollama установлен, в терминале работают `ollama run <model>`.
- Из Python хотя бы один запрос к модели выполнен (скрипт или ноутбук в `projects/`).

---

## Неделя 2: Локальные эмбеддинги и векторное хранилище

**Цель:** получать эмбеддинги локально (sentence-transformers), складывать их в векторную БД и делать поиск.

### Шаги

1. Установить `sentence-transformers`, загрузить модель (например `all-MiniLM-L6-v2` или `nomic-ai/nomic-embed-text-v1.5`).
2. Получить эмбеддинги для нескольких текстов и для одного запроса; убедиться, что размерность совпадает.
3. Выбрать одно векторное хранилище: Chroma (in-memory или persistent) или FAISS.
4. Реализовать: загрузка документов → эмбеддинги → запись в хранилище → поиск по запросу (top-k).
5. Сравнить при желании две модели эмбеддингов на паре примеров (качество/скорость).

### Ссылки

| Ресурс | URL | Зачем |
|--------|-----|--------|
| Sentence Transformers — документация | https://www.sbert.net/ | Установка, использование, быстрый старт |
| Sentence Transformers — Quickstart | https://www.sbert.net/docs/quickstart.html | Минимальный пример: encode, similarity |
| Sentence Transformers на Hugging Face | https://huggingface.co/docs/hub/sentence-transformers | Модели на Hub, использование через библиотеку |
| Модели sentence-transformers на HF | https://huggingface.co/models?library=sentence-transformers | Каталог моделей |
| nomic-embed-text-v1.5 (HF) | https://huggingface.co/nomic-ai/nomic-embed-text-v1.5 | Хорошая открытая модель, длинный контекст |
| Chroma — Getting Started | https://docs.trychroma.com/docs/overview/getting-started | Установка, создание коллекции, add/query |
| Chroma — Python client | https://docs.trychroma.com/docs/run-chroma/clients | Клиенты (ephemeral, persistent) |
| Chroma на GitHub | https://github.com/chroma-core/chroma | Исходный код, примеры |
| LangChain — FAISS | https://python.langchain.com/docs/integrations/vectorstores/faiss | FAISS как векторное хранилище в LangChain |
| MTEB leaderboard (эмбеддинги) | https://huggingface.co/spaces/mteb/leaderboard | Сравнение моделей по метрикам |

### Итог недели

- Есть скрипт/ноутбук: документы → эмбеддинги (sentence-transformers) → Chroma или FAISS → поиск по запросу.
- Записан выбор модели эмбеддингов и хранилища в `projects/`.

---

## Неделя 3: Chunking и стратегии разбиения текста

**Цель:** не просто «вся строка» как один вектор, а осмысленные чанки; сравнить несколько стратегий.

### Шаги

1. Взять один и тот же документ (или папку документов) и разбить тремя способами: фиксированный размер, по разделителям (абзацы/заголовки), при возможности — semantic chunker.
2. Для каждой стратегии: построить индекс, задать 5–10 тестовых вопросов, записать, какие чанки достаются и насколько ответы релевантны.
3. Выбрать стратегию по умолчанию для своего RAG и зафиксировать параметры (chunk_size, overlap, разделители).
4. При желании попробовать semantic chunking в LlamaIndex (требует эмбеддинг-модель).

### Ссылки

| Ресурс | URL | Зачем |
|--------|-----|--------|
| LangChain — Text splitters (обзор) | https://docs.langchain.com/oss/python/integrations/splitters/ | Обзор сплиттеров, когда какой использовать |
| LangChain — RecursiveCharacterTextSplitter | https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter | Рекомендуемый сплиттер по умолчанию |
| LangChain — API reference (splitters) | https://api.python.langchain.com/en/latest/langchain_text_splitters/langchain_text_splitters.html | Список классов, параметры |
| LlamaIndex — Node parsers (обзор) | https://docs.llamaindex.ai/python/framework/module_guides/loading/node_parsers/ | Разбиение документов на узлы |
| LlamaIndex — Node parser modules | https://docs.llamaindex.ai/python/framework/module_guides/loading/node_parsers/modules/ | SentenceSplitter, TokenTextSplitter, CodeSplitter и др. |
| LlamaIndex — Semantic chunking | https://docs.llamaindex.ai/python/framework/examples/node_parsers/semantic_chunking/ | Семантическое разбиение по эмбеддингам |
| Статья: RAG 101 — Chunking strategies | https://towardsdatascience.com/rag-101-chunking-strategies-fdc6f6c2aaec | Обзор стратегий и практика |
| Статья: Chunking strategies for production RAG | https://helicone.ai/blog/rag-chunking-strategies | Production-подход к чанкингу |
| Cohere — Chunking strategies | https://docs.cohere.com/page/chunking-strategies | Краткий обзор стратегий |

### Итог недели

- В проекте используются минимум две стратегии чанкинга; есть сравнение на твоих данных.
- Выбрана и зафиксирована основная стратегия и параметры.

---

## Неделя 4: Сборка полного RAG на локальном стеке

**Цель:** цепочка «документы → чанки → эмбеддинги → векторная БД → поиск → промпт в LLM → ответ» полностью на локальных компонентах.

### Шаги

1. Объединить пайплайн: загрузка документов (из папки/файлов) → выбранный chunking → эмбеддинги (sentence-transformers) → запись в Chroma/FAISS.
2. Реализовать RAG-запрос: запрос пользователя → эмбеддинг запроса → поиск top-k чанков → формирование промпта с контекстом → вызов LLM (Ollama) → вывод ответа.
3. Подобрать промпт (системный + шаблон с контекстом и вопросом).
4. Прогнать 10–20 тестовых вопросов вручную или скриптом и сохранить примеры в `projects/`.

### Ссылки

| Ресурс | URL | Зачем |
|--------|-----|--------|
| LangChain — Retrieval (RAG building blocks) | https://docs.langchain.com/oss/python/langchain/retrieval | Базовые блоки RAG: retriever, цепочка |
| LangChain — RAG chains (tutorial) | https://docs.langchain.com/oss/python/langchain/rag | 2-step RAG и RAG agent |
| LangChain — Retriever interfaces | https://docs.langchain.com/oss/python/integrations/retrievers/ | Retriever, как подключать к цепочке |
| Chroma — Embedding functions | https://docs.trychroma.com/docs/embeddings/embedding-functions | Кастомные эмбеддинги в Chroma |
| Ollama — Embeddings | https://docs.ollama.com/capabilities/embeddings | Эмбеддинги через Ollama (альтернатива sentence-transformers) |

### Итог недели

- Рабочий RAG: от сырых документов до ответа в одном скрипте/ноутбуке.
- Все компоненты локальные: Ollama (LLM), sentence-transformers (или Ollama embed), Chroma/FAISS.

---

## Неделя 5: Retrieval — hybrid search, MMR, reranker (по желанию)

**Цель:** улучшить качество выдачи: не только косинус по эмбеддингам, но и ключевые слова и/или переранжирование.

### Шаги

1. Добавить гибридный поиск: dense (эмбеддинги) + sparse (keyword/BM25), объединить результаты (например через reciprocal rank fusion или взвешенная сумма).
2. Либо/дополнительно: MMR (Maximal Marginal Relevance), чтобы снизить дублирование среди топ-k чанков.
3. По возможности: reranker (CrossEncoder из sentence-transformers) — оставить топ-3–5 после первичного поиска.
4. Замерить на тех же 10–20 вопросах: изменилось ли качество ответов или релевантность чанков.

### Ссылки

| Ресурс | URL | Зачем |
|--------|-----|--------|
| Sentence Transformers — CrossEncoder | https://www.sbert.net/docs/cross_encoder/usage/usage.html | Reranker для пар (query, passage) |
| LangChain — Retriever (MMR и др.) | https://docs.langchain.com/oss/python/integrations/retrievers/ | Идеи и готовые ретриверы |
| LlamaIndex — Hybrid search | https://docs.llamaindex.ai/ (поиск по "hybrid") | Гибридный поиск в LlamaIndex |

### Итог недели

- В RAG включён хотя бы один приём улучшения retrieval (hybrid, MMR или reranker).
- Кратко зафиксировано: что пробовал, что помогло.

---

## Неделя 6–8: Оценка RAG и доведение точности

**Цель:** воспроизводимая оценка качества, итерации по чанкингу/retrieval/промпту до стабильно лучших 60–70%.

### Шаги

1. Сформировать набор для оценки: 20–50 пар (вопрос, эталонный ответ или ключевые факты). Сохранить в `projects/eval_set.json` (или аналог).
2. Реализовать скрипт прогона: для каждого вопроса — ответ RAG; опционально — сохранение retrieved context.
3. Метрики: релевантность ответа (ручная разметка или упрощённый чеклист), при желании — faithfulness (ответ не противоречит контексту). Можно использовать RAGAS с локальной/бесплатной моделью как evaluator.
4. Итерации: менять chunk_size, стратегию чанкинга, top-k, промпт; после каждого изменения перезапускать eval и записывать результаты.
5. Зафиксировать финальную конфигурацию и краткий отчёт: что дало наибольший прирост.

### Ссылки

| Ресурс | URL | Зачем |
|--------|-----|--------|
| RAGAS — документация | https://docs.ragas.io/ | Обзор фреймворка оценки RAG |
| RAGAS — Evaluate a simple RAG | https://docs.ragas.io/en/stable/getstarted/rag_eval | Пошаговая оценка RAG (метрики, код) |
| RAGAS на GitHub | https://github.com/explodinggradients/ragas | Исходный код, примеры, кастомизация |
| RAGAS — метрики | https://docs.ragas.io/en/stable/concepts/metrics/ | Context precision/recall, faithfulness, answer relevancy |

### Итог недели (и фазы)

- Есть воспроизводимый eval и дашборд/таблица с метриками.
- Точность на твоём наборе стабильно выше прежних 60–70%.
- В `projects/` лежат: код RAG, конфиг чанкинга/retrieval, eval_set, краткий отчёт о том, что помогло.

---

## Чеклист по фазе 1

- [ ] Неделя 1: Ollama установлен, вызов LLM из Python работает.
- [ ] Неделя 2: Эмбеддинги (sentence-transformers) + Chroma/FAISS, поиск по запросу.
- [ ] Неделя 3: Несколько стратегий chunking опробованы и выбрана основная.
- [ ] Неделя 4: Полный локальный RAG от документов до ответа.
- [ ] Неделя 5 (опционально): Hybrid/MMR/reranker добавлены и замерены.
- [ ] Недели 6–8: Eval-набор, скрипт оценки, итерации до стабильно лучших 60–70% и отчёт.

После выполнения чеклиста можно переходить к [Фазе 2](../LEARNING_PLAN.md#фаза-2-один-агент-с-инструментами-месяцы-24) (один агент с инструментами).
