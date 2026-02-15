# Урок 3: Supervisor — условная маршрутизация

**Цель:** один узел «supervisor» получает запрос и решает, кому передать: «researcher» или «writer». Условное ребро по ответу LLM (парсим метку из текста или используем structured output).

**Время:** ~1 час. Для простоты в скрипте маршрутизация по ключевому слову в ответе supervisor (например «research» → researcher, «write» → writer). В реальном проекте лучше использовать tool/structured output.

---

## Теория: паттерн Supervisor

**Supervisor** — один узел, который получает запрос и **решает**, какому агенту его передать. Это условная маршрутизация: в зависимости от типа задачи вызывается разный агент. Supervisor сам может быть LLM: «По этому запросу нужен исследователь или писатель?» — ответ «RESEARCH» / «WRITE» парсится и выбирается следующий узел.

**Условные рёбра:** после supervisor добавляется `add_conditional_edges(supervisor, route_fn, {"researcher": researcher_node, "writer": writer_node})`. Функция `route_fn` получает state, возвращает имя узла (или END), и граф переходит туда.

**Надёжность маршрутизации:** парсинг свободного текста («ответь RESEARCH или WRITE») хрупок. Лучше использовать tool calling или structured output (JSON schema), чтобы модель возвращала строго заданные значения.

---

## Запуск

```bash
python scripts/lesson_03_supervisor.py
```

Дальше: [Урок 4](lesson_04_three_agents.md).
