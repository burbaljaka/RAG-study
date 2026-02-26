"""
Урок 5: полный пайплайн исследователь -> автор -> рецензент с циклом правок.

Если рецензент возвращает VERDICT: REVISE — черновик снова уходит автору, затем снова рецензенту.
Лимит итераций (MAX_REVISIONS), чтобы избежать бесконечного цикла.
"""

import re
from typing import TypedDict
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END

MODEL = "qwen2.5:7b"
MAX_REVISIONS = 2  # максимум циклов ревью → автор → ревью


class State(TypedDict, total=False):
    query: str
    facts: str
    draft: str
    final: str
    revision_count: int
    review_verdict: str


def researcher_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    out = llm.invoke([
        SystemMessage(content="Ты исследователь. Дай только факты списком."),
        HumanMessage(content=state["query"]),
    ])
    return {"facts": out.content}


def writer_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    if state.get("final"):
        prompt = (
            f"Факты:\n{state['facts']}\n\n"
            "Рецензент попросил правки. Комментарии и текущий вариант:\n"
            f"{state['final']}\n\nНапиши новый черновик (2–3 предложения) с учётом правок."
        )
    else:
        prompt = f"Факты:\n{state['facts']}\n\nЧерновик:"
    out = llm.invoke([
        SystemMessage(content="Ты автор. По фактам напиши короткий черновик (2–3 предложения)."),
        HumanMessage(content=prompt),
    ])
    return {"draft": out.content}


def _parse_reviewer_output(content: str) -> tuple[str, str]:
    """Извлекает VERDICT (ok/revise) и итоговый текст из ответа рецензента."""
    content = content.strip()
    verdict = "ok"
    text = content
    match = re.match(r"VERDICT:\s*(OK|REVISE)\s*\n?", content, re.IGNORECASE)
    if match:
        verdict = "revise" if match.group(1).upper() == "REVISE" else "ok"
        text = content[match.end():].strip()
    return verdict, text or content


def reviewer_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.2)
    out = llm.invoke([
        SystemMessage(content=(
            "Ты рецензент. Оцени черновик и либо прими его, либо запроси правки.\n"
            "Ответь СТРОГО в формате:\n"
            "VERDICT: OK\n"
            "или\n"
            "VERDICT: REVISE\n"
            "Затем пустая строка, затем итоговый текст (если OK — улучшенный вариант, если REVISE — кратко, что исправить и свой вариант)."
        )),
        HumanMessage(content=f"Черновик:\n{state['draft']}\n\nТвой ответ:"),
    ])
    verdict, final_text = _parse_reviewer_output(out.content)
    revision_count = state.get("revision_count", 0) + 1
    return {
        "final": final_text,
        "review_verdict": verdict,
        "revision_count": revision_count,
    }


def route_after_review(state: State) -> str:
    """После рецензента: вернуться к автору при REVISE и не превышен лимит, иначе конец."""
    if state.get("review_verdict") != "revise":
        return "end"
    if state.get("revision_count", 0) >= MAX_REVISIONS:
        return "end"
    return "writer"


def main() -> None:
    builder = StateGraph(State)
    builder.add_node("researcher", researcher_node)
    builder.add_node("writer", writer_node)
    builder.add_node("reviewer", reviewer_node)
    builder.add_edge(START, "researcher")
    builder.add_edge("researcher", "writer")
    builder.add_edge("writer", "reviewer")
    builder.add_conditional_edges("reviewer", route_after_review, {"writer": "writer", "end": END})

    graph = builder.compile()
    query = "Что такое RAG и зачем он нужен?"
    result = graph.invoke({
        "query": query,
        "facts": "",
        "draft": "",
        "final": "",
        "revision_count": 0,
        "review_verdict": "",
    })

    print("=== Пайплайн: исследование -> черновик -> ревью (с циклом правок) ===\n")
    print("Запрос:", query)
    print("\nФакты:", result["facts"][:250])
    print("\nЧерновик:", result["draft"][:250])
    print("\nИтог (после ревью):", result["final"])
    if result.get("revision_count", 0) > 1:
        print(f"\n(Циклов ревью: {result['revision_count']})")


if __name__ == "__main__":
    main()
