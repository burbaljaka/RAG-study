# План фазы 4: Продакшен и надёжность (по неделям)

**Ориентир:** 2 ч/день, ~2 месяца.

---

## Неделя 1: FastAPI-обёртка вокруг агента

**Цель:** один эндпоинт POST /ask (или /chat), тело — запрос пользователя, ответ — текст агента. Запуск через uvicorn.

| Ресурс | URL |
|--------|-----|
| FastAPI — First steps | https://fastapi.tiangolo.com/tutorial/first-steps/ |
| FastAPI — Request Body | https://fastapi.tiangolo.com/tutorial/body/ |

**Урок:** [lesson_01_fastapi_agent](lessons/lesson_01_fastapi_agent.md).

---

## Неделя 2: Эвал агента

**Цель:** набор тест-кейсов (вопрос + ожидаемые ключевые слова или критерий успеха), скрипт прогона, метрика «% успешных».

| Ресурс | URL |
|--------|-----|
| LangGraph — Test | https://docs.langchain.com/oss/python/langgraph/test |
| LangSmith (опционально) | https://docs.smith.langchain.com/ |

**Урок:** [lesson_02_agent_eval](lessons/lesson_02_agent_eval.md).

---

## Неделя 3: Логирование вызовов LLM и tools

**Цель:** каждый запрос к LLM и каждый tool call логировать в структурированном виде (JSON) в файл или stdout. По trace_id можно воспроизвести цепочку.

**Урок:** [lesson_03_logging](lessons/lesson_03_logging.md).

---

## Неделя 4: Таймауты и retry

**Цель:** таймаут на вызов Ollama и на каждый tool; при ошибке — retry 1–2 раза или fallback-ответ.

**Урок:** [lesson_04_timeouts_retry](lessons/lesson_04_timeouts_retry.md).

---

## Неделя 5: Деплой (Docker)

**Цель:** Dockerfile для сервиса (FastAPI + агент), docker-compose при необходимости. Запуск локально через docker run.

| Ресурс | URL |
|--------|-----|
| FastAPI — Docker | https://fastapi.tiangolo.com/deployment/docker/ |

**Урок:** [lesson_05_docker](lessons/lesson_05_docker.md).

---

## Чеклист фазы 4

- [ ] FastAPI с эндпоинтом /ask (или /chat) для агента.
- [ ] Эвал: 20–30 кейсов, скрипт, метрика % успешных.
- [ ] Логи: все вызовы LLM и tools в файле/stdout.
- [ ] Таймауты и retry настроены.
- [ ] Сервис запускается в Docker.

Дальше: [Фаза 5 — Senior](../phase_05_senior/README.md).
