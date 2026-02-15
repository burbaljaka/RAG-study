# План фазы 3: Мультиагентные системы (по неделям)

**Ориентир:** 2 ч/день, ~2 месяца.

---

## Неделя 1: Два агента и ручная передача

**Цель:** два «агента» с разными системными промптами (ролями), ручная передача выхода одного во вход другого.

| Ресурс | URL |
|--------|-----|
| LangGraph — Overview | https://docs.langchain.com/oss/python/langgraph/overview |
| LangGraph — Quickstart | https://docs.langchain.com/oss/python/langgraph/quickstart |

**Урок:** [lesson_01_two_agents](lessons/lesson_01_two_agents.md).

---

## Неделя 2: Граф с двумя узлами

**Цель:** LangGraph StateGraph: два узла (агент A, агент B), линейный поток START → A → B → END.

| Ресурс | URL |
|--------|-----|
| LangGraph — Graph API | https://docs.langchain.com/oss/python/langgraph/graph-api |
| LangGraph — Conditional edges | https://docs.langchain.com/oss/python/langgraph/conditional-edges |

**Урок:** [lesson_02_graph_two_nodes](lessons/lesson_02_graph_two_nodes.md).

---

## Неделя 3: Supervisor и условная маршрутизация

**Цель:** узел «supervisor» решает, какому агенту передать задачу; conditional_edges по ответу LLM.

| Ресурс | URL |
|--------|-----|
| LangGraph — Multi-agent | https://docs.langchain.com/oss/python/langgraph/multi-agent |
| LangGraph tutorials | https://langchain-ai.github.io/langgraph/tutorials/ |

**Урок:** [lesson_03_supervisor](lessons/lesson_03_supervisor.md).

---

## Неделя 4–5: Три агента (Исследователь, Автор, Рецензент)

**Цель:** пайплайн: запрос → Исследователь (поиск/RAG) → Автор (черновик) → Рецензент (правки) → итог. Фиксированный порядок или supervisor.

| Ресурс | URL |
|--------|-----|
| LangGraph — Subgraphs | https://docs.langchain.com/oss/python/langgraph/use-subgraphs |
| CrewAI (альтернатива) | https://docs.crewai.com/ |

**Уроки:** [lesson_04_three_agents](lessons/lesson_04_three_agents.md), [lesson_05_pipeline](lessons/lesson_05_pipeline.md).

---

## Чеклист фазы 3

- [ ] Два агента с разными ролями обмениваются сообщениями в графе.
- [ ] Реализован supervisor (один узел решает, кому передать).
- [ ] Работает цепочка из 3 агентов: исследование → черновик → ревью → итог.

Дальше: [Фаза 4 — продакшен](../phase_04_production/README.md).
