"""
Урок 2: память — факты в Chroma, выборка по эмбеддингам (sentence-transformers).

Раньше был отбор по ключевым словам; теперь поиск по семантическому сходству.
"""

import uuid
from typing import Optional

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
import chromadb
from chromadb.utils import embedding_functions

MODEL = "qwen2.5:7b"
CHROMA_PATH = "./chroma_memory"
EMBEDDING_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"

_client: Optional[chromadb.PersistentClient] = None
_collection: Optional[chromadb.Collection] = None


def _get_collection() -> chromadb.Collection:
    global _client, _collection
    if _collection is None:
        _client = chromadb.PersistentClient(path=CHROMA_PATH)
        ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name=EMBEDDING_MODEL)
        _collection = _client.get_or_create_collection("memory", embedding_function=ef)
    return _collection


def add_fact(fact: str) -> None:
    coll = _get_collection()
    doc_id = f"fact_{uuid.uuid4().hex[:8]}"
    coll.add(documents=[fact], ids=[doc_id])


def get_relevant_facts(query: str, top_k: int = 3) -> list[str]:
    """Поиск по эмбеддингам: возвращает факты, наиболее близкие по смыслу к запросу."""
    coll = _get_collection()
    if coll.count() == 0:
        return []
    result = coll.query(query_texts=[query], n_results=min(top_k, coll.count()))
    docs = result["documents"]
    return docs[0] if docs and docs[0] else []


def main() -> None:
    coll = _get_collection()
    if coll.count() > 0:
        coll.delete(ids=coll.get()["ids"])  # чистый демо-запуск; убери, чтобы копить факты между запусками
    add_fact("Пользователь предпочитает отвечать кратко.")
    add_fact("Интересуется RAG и локальными моделями.")
    add_fact("Работает на Python и FastAPI.")

    query = "Что ты знаешь о моих предпочтениях?"
    facts = get_relevant_facts(query)
    context = "\n".join(facts) if facts else "Нет релевантных фактов."

    llm = ChatOllama(model=MODEL, temperature=0.5)
    out = llm.invoke([
        SystemMessage(content="Ты помощник. Учитывай контекст из памяти о пользователе."),
        HumanMessage(content=f"Память (релевантное):\n{context}\n\nВопрос пользователя: {query}"),
    ])
    print("Контекст из памяти:", context)
    print("Ответ:", out.content)


if __name__ == "__main__":
    main()
