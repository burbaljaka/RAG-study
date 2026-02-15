"""
Урок 3: граф с циклом — generate -> check -> (если плохо) снова generate, иначе END.
"""

from typing import Literal
from typing_extensions import TypedDict
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END

MODEL = "qwen2.5:7b"
MAX_ITERATIONS = 3


class State(TypedDict):
    query: str
    response: str
    iteration: int
    ok: bool


def generate_node(state: State) -> dict:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    prompt = state["query"] if state["iteration"] == 0 else (
        f"Запрос: {state['query']}. Предыдущий ответ был отклонён (слишком короткий). Дай развёрнутый ответ."
    )
    out = llm.invoke([
        SystemMessage(content="Отвечай развёрнуто, минимум 2 предложения."),
        HumanMessage(content=prompt),
    ])
    return {"response": out.content, "iteration": state["iteration"] + 1}


def check_node(state: State) -> dict:
    # Упрощённая проверка: ответ не короче 10 слов
    words = len((state["response"] or "").split())
    ok = words >= 10
    return {"ok": ok}


def route_after_check(state: State) -> Literal["generate", "__end__"]:
    if state.get("ok") or state["iteration"] >= MAX_ITERATIONS:
        return "__end__"
    return "generate"


def main() -> None:
    builder = StateGraph(State)
    builder.add_node("generate", generate_node)
    builder.add_node("check", check_node)
    builder.add_edge(START, "generate")
    builder.add_edge("generate", "check")
    builder.add_conditional_edges("check", route_after_check, ["generate", END])

    graph = builder.compile()
    result = graph.invoke({
        "query": "Что такое RAG?",
        "response": "",
        "iteration": 0,
        "ok": False,
    })
    print("Ответ:", result["response"])
    print("Итераций:", result["iteration"], "| OK:", result["ok"])


if __name__ == "__main__":
    main()
