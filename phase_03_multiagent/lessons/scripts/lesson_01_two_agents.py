"""
Урок 1: два агента с разными системными промптами, ручная передача выхода.
"""

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

MODEL = "qwen2.5:7b"

RESEARCHER_SYSTEM = "Ты исследователь. Дай только сухие факты по теме, списком, без воды."
EDITOR_SYSTEM = "Ты редактор. По приведённым фактам напиши один короткий абзац для блога."


def main() -> None:
    llm = ChatOllama(model=MODEL, temperature=0.3)
    query = "Расскажи про RAG (Retrieval-Augmented Generation)."

    researcher_out = llm.invoke([
        SystemMessage(content=RESEARCHER_SYSTEM),
        HumanMessage(content=query),
    ])
    facts = researcher_out.content
    print("Исследователь (факты):\n", facts[:400], "\n")

    editor_out = llm.invoke([
        SystemMessage(content=EDITOR_SYSTEM),
        HumanMessage(content=f"Факты:\n{facts}\n\nНапиши один абзац."),
    ])
    print("Редактор (абзац):\n", editor_out.content)


if __name__ == "__main__":
    main()
