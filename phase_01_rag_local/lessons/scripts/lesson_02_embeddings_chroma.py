"""
Урок 2: эмбеддинги (sentence-transformers) и векторный поиск в Chroma.

Установка: pip install sentence-transformers chromadb
"""

import chromadb
from sentence_transformers import SentenceTransformer

# Модель небольшая, при первом запуске скачается с Hugging Face
# EMBEDDING_MODEL = "all-MiniLM-L6-v2"
EMBEDDING_MODEL = "nomic-ai/nomic-embed-text-v1.5"

# Пример документов и запроса
DOCUMENTS = [
    "RAG — это подход, когда к запросу подмешивают релевантные фрагменты из базы документов.",
    "Ollama позволяет запускать большие языковые модели локально на своём компьютере.",
    "Эмбеддинги превращают текст в вектор чисел для семантического поиска.",
]
QUERY = "Как искать по смыслу текста?"
TOP_K = 2


def main() -> None:
    print("Загрузка модели эмбеддингов...")
    model = SentenceTransformer(EMBEDDING_MODEL, trust_remote_code=True)

    print("Вычисление эмбеддингов для документов...")
    doc_embeddings = model.encode(DOCUMENTS).tolist()

    # Chroma: persistent — данные сохранятся в папке
    client = chromadb.PersistentClient(path="./chroma_lesson02")
    collection = client.get_or_create_collection(
        name="lesson02",
        metadata={"description": "Урок 2 — эмбеддинги и поиск"},
    )

    # Добавляем документы (при повторном запуске лучше очистить или использовать другую коллекцию)
    ids = [f"doc_{i}" for i in range(len(DOCUMENTS))]
    collection.add(ids=ids, embeddings=doc_embeddings, documents=DOCUMENTS)

    print("Поиск по запросу...")
    query_embedding = model.encode([QUERY]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=TOP_K,
        include=["documents", "distances"],
    )

    print(f"\nЗапрос: {QUERY}\n")
    print("Топ-2 документа:")
    for i, (doc, dist) in enumerate(
        zip(results["documents"][0], results["distances"][0]), start=1
    ):
        print(f"  {i}. (расстояние {dist:.4f}) {doc}")


if __name__ == "__main__":
    main()
