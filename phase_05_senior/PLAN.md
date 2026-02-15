# План фазы 5: Senior-уровень (по неделям)

**Ориентир:** 2 ч/день, ~2–4 месяца.

---

## Неделя 1–2: Plan-and-Execute

**Цель:** агент сначала строит план (список шагов), затем выполняет по шагам; при необходимости перепланирует.

| Ресурс | URL |
|--------|-----|
| LangChain — Plan-and-execute | https://docs.langchain.com/oss/python/langchain/plan-and-execute |
| LangGraph — ReAct / loops | https://docs.langchain.com/oss/python/langgraph/quickstart |

**Урок:** [lesson_01_plan_execute](lessons/lesson_01_plan_execute.md).

---

## Неделя 3: Долгая память

**Цель:** хранить факты о пользователе/сессии, подмешивать в контекст. Простая реализация: список «воспоминаний» + выборка по релевантности к запросу (эмбеддинги или ключевые слова).

| Ресурс | URL |
|--------|-----|
| LangGraph — Memory | https://docs.langchain.com/oss/python/langgraph/add-memory |
| LangChain — Memory | https://docs.langchain.com/oss/python/langchain/long-term-memory |

**Урок:** [lesson_02_memory](lessons/lesson_02_memory.md).

---

## Неделя 4: Сложные графы (циклы, ветвления)

**Цель:** граф с циклом «повтор до успеха» или параллельными ветками. Один нетривиальный сценарий в LangGraph.

| Ресурс | URL |
|--------|-----|
| LangGraph — Conditional edges | https://docs.langchain.com/oss/python/langgraph/conditional-edges |
| LangGraph — Subgraphs | https://docs.langchain.com/oss/python/langgraph/use-subgraphs |

**Урок:** [lesson_03_langgraph_loop](lessons/lesson_03_langgraph_loop.md).

---

## Неделя 5–6: Портфолио и интервью

**Цель:** 2–3 проекта в GitHub с README (как запустить, что измеряли). Подготовить рассказ: архитектура, компромиссы, как улучшал точность.

**Урок:** [lesson_04_portfolio](lessons/lesson_04_portfolio.md).

---

## Чеклист фазы 5

- [ ] Реализован plan-and-execute или аналог (план → выполнение по шагам).
- [ ] Добавлена простая долгая память (факты + подмешивание в контекст).
- [ ] Собран нетривиальный граф (цикл или ветвления).
- [ ] Портфолио: README, метрики, готовность к рассказу на собеседовании.

На этом план обучения по фазам завершён.
