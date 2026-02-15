"""
Урок 3: supervisor — один узел решает, кому передать задачу (researcher или writer).
Маршрутизация по ключевому слову в ответе (для простоты).
"""

from typing import Literal
from typing_extensions import TypedDict
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END

MODEL = "qwen2.5:7b"


class State(TypedDict):
    query: str
    route: str
    result: str


def supervisor_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0)
    out = llm.invoke([
        SystemMessage(content="Ты диспетчер. Ответь одним словом: RESEARCH или WRITE — кому передать запрос пользователя."),
        HumanMessage(content=state["query"]),
    ])
    text = (out.content or "").upper()
    route = "researcher" if "RESEARCH" in text else "writer"
    return {"route": route}


def researcher_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    out = llm.invoke([
        SystemMessage(content="Дай только факты списком."),
        HumanMessage(content=state["query"]),
    ])
    return {"result": out.content}


def writer_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    out = llm.invoke([
        SystemMessage(content="Напиши один короткий абзац."),
        HumanMessage(content=state["query"]),
    ])
    return {"result": out.content}


def route_after_supervisor(state: State) -> Literal["researcher", "writer"]:
    return state["route"]  # type: ignore


def main() -> None:
    builder = StateGraph(State)
    builder.add_node("supervisor", supervisor_node)
    builder.add_node("researcher", researcher_node)
    builder.add_node("writer", writer_node)
    builder.add_edge(START, "supervisor")
    builder.add_conditional_edges("supervisor", route_after_supervisor, ["researcher", "writer"])
    builder.add_edge("researcher", END)
    builder.add_edge("writer", END)

    graph = builder.compile()
    result = graph.invoke({"query": "Что такое RAG? Дай факты.", "route": "", "result": ""})
    print("Маршрут:", result.get("route"), "| Результат:", (result.get("result") or "")[:300])


if __name__ == "__main__":
    main()
