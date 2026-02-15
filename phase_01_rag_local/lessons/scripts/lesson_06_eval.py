"""
Урок 6: простая оценка RAG по тест-набору.

Успех = в ответе RAG встречается хотя бы одно из expected_keywords (без учёта регистра).
Зависимости: как в уроке 4 (sentence-transformers, chromadb, langchain-ollama, langchain-text-splitters).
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

# Тест-набор: вопрос и ключевые слова, которые должны быть в ответе
EVAL_CASES = [
    {"question": "Что такое RAG?", "expected_keywords": ["документ", "контекст", "фрагмент", "retrieval"]},
    {"question": "От чего зависит качество RAG?", "expected_keywords": ["чанк", "размер", "документ", "разбит"]},
    {"question": "Как ищут релевантные куски текста?", "expected_keywords": ["эмбеддинг", "поиск", "вектор"]},
]

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "llama3.2:3b"
CHROMA_PATH = "./chroma_lesson06"
TOP_K = 3


def build_index(chunks: list[str], model: SentenceTransformer, client: chromadb.PersistentClient) -> chromadb.Collection:
    try:
        client.delete_collection("lesson06")
    except Exception:
        pass
    coll = client.create_collection("lesson06", metadata={"description": "Eval RAG"})
    embeddings = model.encode(chunks).tolist()
    ids = [f"c_{i}" for i in range(len(chunks))]
    coll.add(ids=ids, embeddings=embeddings, documents=chunks)
    return coll


def ask_rag(
    question: str,
    coll: chromadb.Collection,
    model: SentenceTransformer,
    llm: ChatOllama,
    top_k: int = TOP_K,
) -> str:
    q_emb = model.encode([question]).tolist()
    res = coll.query(query_embeddings=q_emb, n_results=top_k, include=["documents"])
    context = "\n\n".join(res["documents"][0])
    system = "Ты отвечаешь только на основе приведённого контекста. Если в контексте нет ответа, скажи об этом."
    user = f"Контекст:\n{context}\n\nВопрос: {question}"
    response = llm.invoke([("system", system), ("human", user)])
    return response.content


def check_keywords(answer: str, keywords: list[str]) -> bool:
    lower = answer.lower()
    return any(kw.lower() in lower for kw in keywords)


def main() -> None:
    splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=30)
    chunks = splitter.split_text(SAMPLE_TEXT)
    model = SentenceTransformer(EMBEDDING_MODEL)
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    coll = build_index(chunks, model, client)
    llm = ChatOllama(model=LLM_MODEL, temperature=0.2)

    passed = 0
    for i, case in enumerate(EVAL_CASES, start=1):
        q = case["question"]
        keywords = case["expected_keywords"]
        answer = ask_rag(q, coll, model, llm)
        ok = check_keywords(answer, keywords)
        if ok:
            passed += 1
        print(f"Кейс {i}: {q}")
        print(f"  Ответ: {answer[:200]}...")
        print(f"  Ожидаемые слова: {keywords} -> {'OK' if ok else 'FAIL'}\n")

    total = len(EVAL_CASES)
    pct = 100.0 * passed / total if total else 0
    print(f"Итого: {passed}/{total} ({pct:.0f}%)")


if __name__ == "__main__":
    main()
