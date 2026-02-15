"""
Урок 4: полный RAG — чанки, Chroma, запрос к Ollama.

Нужно: Ollama запущен, модель скачана (например llama3.2:3b).
Установка: pip install sentence-transformers chromadb langchain-ollama langchain-text-splitters
"""

from langchain_ollama import ChatOllama
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb

SAMPLE_TEXT = """
RAG (Retrieval-Augmented Generation) — это подход, при котором ответ модели дополняется релевантными фрагментами из базы документов.
Сначала по запросу пользователя ищут похожие по смыслу куски текста. Для этого текст заранее разбивают на чанки и превращают в эмбеддинги. Поиск возвращает несколько наиболее подходящих чанков.
Затем эти чанки подставляют в промпт к большой языковой модели вместе с вопросом. Модель генерирует ответ, опираясь на контекст, а не только на свои знания.
Качество RAG сильно зависит от того, как разбиты документы: слишком мелкие чанки теряют контекст, слишком крупные смешивают разные темы и ухудшают точность поиска.
"""

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "llama3.2:3b"
CHROMA_PATH = "./chroma_lesson04"
TOP_K = 5
QUERY = "От чего зависит качество RAG? Ответь кратко по пунктам."


def main() -> None:
    # 1. Чанки
    splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=30)
    chunks = splitter.split_text(SAMPLE_TEXT)
    print(f"Чанков: {len(chunks)}\n")

    # 2. Эмбеддинги и Chroma
    model = SentenceTransformer(EMBEDDING_MODEL)
    embeddings = model.encode(chunks).tolist()
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    coll = client.get_or_create_collection("lesson04", metadata={"description": "RAG lesson"})
    ids = [f"c_{i}" for i in range(len(chunks))]
    coll.add(ids=ids, embeddings=embeddings, documents=chunks)

    # 3. Поиск по запросу
    query_emb = model.encode([QUERY]).tolist()
    results = coll.query(query_embeddings=query_emb, n_results=TOP_K, include=["documents"])
    context_chunks = results["documents"][0]
    context = "\n\n".join(context_chunks)

    # 4. Промпт и вызов LLM
    system = "Ты отвечаешь только на основе приведённого контекста. Если в контексте нет ответа, скажи об этом."
    user_text = f"Контекст:\n{context}\n\nВопрос: {QUERY}"
    llm = ChatOllama(model=LLM_MODEL, temperature=0.2)
    response = llm.invoke([("system", system), ("human", user_text)])

    print("Контекст (топ чанки):\n", context[:500], "\n...\n")
    print("Вопрос:", QUERY)
    print("Ответ:", response.content)


if __name__ == "__main__":
    main()
