"""
Урок 2: простая память — список фактов, выборка по ключевым словам запроса.
"""

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

MODEL = "qwen2.5:7b"

MEMORY: list[str] = []


def add_fact(fact: str) -> None:
    MEMORY.append(fact)


def get_relevant_facts(query: str, top_k: int = 3) -> list[str]:
    """По совпадению слов: факты, в которых есть слова из запроса."""
    q_words = set(query.lower().split())
    scored = []
    for f in MEMORY:
        f_words = set(f.lower().split())
        overlap = len(q_words & f_words)
        if overlap > 0:
            scored.append((overlap, f))
    scored.sort(key=lambda x: -x[0])
    return [f for _, f in scored[:top_k]]


def main() -> None:
    add_fact("Пользователь предпочитает отвечать кратко.")
    add_fact("Интересуется RAG и локальными моделями.")
    add_fact("Работает на Python и FastAPI.")

    query = "Что ты знаешь о моих предпочтениях?"
    facts = get_relevant_facts(query)
    context = "\n".join(facts) if facts else "Нет релевантных фактов."

    llm = ChatOllama(model=MODEL, temperature=0.2)
    out = llm.invoke([
        SystemMessage(content="Ты помощник. Учитывай контекст из памяти о пользователе."),
        HumanMessage(content=f"Память (релевантное):\n{context}\n\nВопрос пользователя: {query}"),
    ])
    print("Контекст из памяти:", context)
    print("Ответ:", out.content)


if __name__ == "__main__":
    main()
