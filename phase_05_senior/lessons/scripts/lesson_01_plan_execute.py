"""
Урок 1: Plan-and-Execute — LLM генерирует план шагов, затем мы «выполняем» каждый шаг.
Упрощённо: план в виде нумерованного списка, парсим строки типа "1. ...", "2. ...".
"""

import re
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

MODEL = "qwen2.5:7b"

PLANNER_PROMPT = """Ты планировщик. Для задачи пользователя составь план из 2-4 конкретных шагов.
Ответь только нумерованным списком, каждый шаг с новой строки, например:
1. Шаг первый
2. Шаг второй
"""


def get_plan(task: str) -> list[str]:
    llm = ChatOllama(model=MODEL, temperature=0.2)
    out = llm.invoke([
        SystemMessage(content=PLANNER_PROMPT),
        HumanMessage(content=task),
    ])
    text = out.content or ""
    steps = re.findall(r"\d+\.\s*(.+)", text)
    return [s.strip() for s in steps if s.strip()]


def execute_step(step: str, step_num: int) -> str:
    """Заглушка: в реальности здесь вызов tool или подграфа."""
    return f"[Выполнено] Шаг {step_num}: {step}"


def main() -> None:
    task = "Подготовь краткий отчёт о RAG (Retrieval-Augmented Generation): что это и зачем."
    print("Задача:", task)
    plan = get_plan(task)
    print("План:", plan)
    for i, step in enumerate(plan, 1):
        result = execute_step(step, i)
        print(result)
    print("Готово.")


if __name__ == "__main__":
    main()
