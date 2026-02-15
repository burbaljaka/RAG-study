"""
Урок 4: три агента — Исследователь -> Автор -> Рецензент (фиксированный порядок).
"""

from typing import TypedDict
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END

MODEL = "qwen2.5:7b"


class State(TypedDict):
    query: str
    facts: str
    draft: str
    final: str


def researcher_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    out = llm.invoke([
        SystemMessage(content="Ты исследователь. Дай только факты по теме, списком."),
        HumanMessage(content=state["query"]),
    ])
    return {"facts": out.content}


def writer_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    out = llm.invoke([
        SystemMessage(content="Ты автор. По фактам напиши короткий черновик (2–3 предложения)."),
        HumanMessage(content=f"Факты:\n{state['facts']}\n\nЧерновик:"),
    ])
    return {"draft": out.content}


def reviewer_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.2)
    out = llm.invoke([
        SystemMessage(content="Ты рецензент. Кратко исправь и улучши текст. Выдай только итоговый вариант."),
        HumanMessage(content=f"Черновик:\n{state['draft']}\n\nИтог:"),
    ])
    return {"final": out.content}


def main() -> None:
    builder = StateGraph(State)
    builder.add_node("researcher", researcher_node)
    builder.add_node("writer", writer_node)
    builder.add_node("reviewer", reviewer_node)
    builder.add_edge(START, "researcher")
    builder.add_edge("researcher", "writer")
    builder.add_edge("writer", "reviewer")
    builder.add_edge("reviewer", END)

    graph = builder.compile()
    result = graph.invoke({
        "query": "Что такое RAG и зачем он нужен?",
        "facts": "",
        "draft": "",
        "final": "",
    })
    print("Факты:", result["facts"][:200], "\n")
    print("Черновик:", result["draft"][:200], "\n")
    print("Итог:", result["final"])


if __name__ == "__main__":
    main()
