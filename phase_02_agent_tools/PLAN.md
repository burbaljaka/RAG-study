# План фазы 2: Один агент с инструментами (по неделям)

**Ориентир:** 2 ч/день, 2–2,5 месяца. Для tool calling нужна модель Ollama с поддержкой tools (см. урок 1).

---

## Неделя 1: Tool use в Ollama и первый инструмент

**Цель:** убедиться, что выбранная модель поддерживает tool calling, описать один инструмент и вызвать его через LangChain.

| Ресурс | URL |
|--------|-----|
| Ollama — Tool calling | https://docs.ollama.com/capabilities/tool-calling |
| Ollama — модели с tools | https://ollama.com/search?c=tools |
| LangChain + ChatOllama (tool calling) | https://docs.langchain.com/oss/python/integrations/providers/ollama |
| LangChain — Tools (обзор) | https://docs.langchain.com/oss/python/langchain/tools |

**Уроки:** [lesson_01_tools_ollama](lessons/lesson_01_tools_ollama.md), [lesson_02_agent_two_tools](lessons/lesson_02_agent_two_tools.md).

---

## Неделя 2–3: ReAct-агент на LangGraph

**Цель:** собрать агента с циклом «LLM → tool call → выполнение → снова LLM» на LangGraph (StateGraph или prebuilt).

| Ресурс | URL |
|--------|-----|
| LangGraph — Quickstart | https://docs.langchain.com/oss/python/langgraph/quickstart |
| LangGraph — Install | https://docs.langchain.com/oss/python/langgraph/install |
| LangGraph — StateGraph | https://docs.langchain.com/oss/python/langgraph/graph-api |
| LangGraph — Conditional edges | https://docs.langchain.com/oss/python/langgraph/conditional-edges |

**Уроки:** [lesson_03_react_agent](lessons/lesson_03_react_agent.md), [lesson_04_agent_four_tools](lessons/lesson_04_agent_four_tools.md).

---

## Неделя 4: Контекст и многошаговые сценарии

**Цель:** ограничение истории (или суммаризация), проверка сценариев «найди X и посчитай Y», «узнай Z и напиши кратко».

| Ресурс | URL |
|--------|-----|
| LangGraph — Memory | https://docs.langchain.com/oss/python/langgraph/add-memory |
| LangChain — Message history | https://docs.langchain.com/oss/python/langchain/messages |

**Урок:** [lesson_05_context_and_multi_step](lessons/lesson_05_context_and_multi_step.md).

---

## Чеклист фазы 2

- [ ] Модель Ollama с поддержкой tools установлена и вызывается из Python.
- [ ] Агент с 2+ инструментами (калькулятор, поиск или аналог) работает на LangGraph.
- [ ] Агент с 4–5 tools (в т.ч. опционально RAG из фазы 1) доводит многошаговые задачи до конца.
- [ ] Проверены сценарии: комбинация инструментов, обрезка контекста при длинном диалоге.

Дальше: [Фаза 3 — мультиагентные системы](../phase_03_multiagent/README.md).
