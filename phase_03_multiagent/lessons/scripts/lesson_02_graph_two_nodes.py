"""
Урок 2: граф с двумя узлами — researcher -> editor.
"""

from typing import TypedDict
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END

MODEL = "qwen2.5:7b"


class State(TypedDict):
    query: str
    facts: str
    final: str


def researcher_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    out = llm.invoke([
        SystemMessage(content="Ты исследователь. Дай только факты списком."),
        HumanMessage(content=state["query"]),
    ])
    return {"facts": out.content}


def editor_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    out = llm.invoke([
        SystemMessage(content="Ты редактор. По фактам напиши один абзац."),
        HumanMessage(content=f"Факты:\n{state['facts']}\n\nНапиши абзац."),
    ])
    return {"final": out.content}


def main() -> None:
    builder = StateGraph(State)
    builder.add_node("researcher", researcher_node)
    builder.add_node("editor", editor_node)
    builder.add_edge(START, "researcher")
    builder.add_edge("researcher", "editor")
    builder.add_edge("editor", END)

    graph = builder.compile()
    result = graph.invoke({"query": "Что такое RAG? Кратко.", "facts": "", "final": ""})

    print("Факты:", result["facts"][:300], "\n")
    print("Итог:", result["final"])


if __name__ == "__main__":
    main()
