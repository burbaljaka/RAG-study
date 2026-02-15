"""
Урок 5: reranker — переранжирование кандидатов CrossEncoder.

Используется только sentence-transformers (CrossEncoder).
При первом запуске скачается модель cross-encoder/ms-marco-MiniLM-L-6-v2.
"""

from sentence_transformers import CrossEncoder

QUERY = "От чего зависит качество RAG?"
# Кандидаты в том же порядке, как мог бы вернуть векторный поиск
CANDIDATES = [
    "Качество RAG сильно зависит от того, как разбиты документы: слишком мелкие чанки теряют контекст, слишком крупные смешивают разные темы.",
    "RAG — это подход, при котором ответ модели дополняется релевантными фрагментами из базы документов.",
    "Для этого текст заранее разбивают на чанки и превращают в эмбеддинги. Поиск возвращает несколько наиболее подходящих чанков.",
]
TOP_N = 2


def main() -> None:
    model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
    pairs = [(QUERY, c) for c in CANDIDATES]
    scores = model.predict(pairs)

    # Сортируем по убыванию score
    ranked = sorted(zip(CANDIDATES, scores), key=lambda x: x[1], reverse=True)

    print("Запрос:", QUERY)
    print("\nДо rerank (порядок кандидатов как из векторного поиска):")
    for i, c in enumerate(CANDIDATES, start=1):
        print(f"  {i}. {c[:80]}...")
    print("\nПосле rerank (топ-{} по CrossEncoder):".format(TOP_N))
    for i, (c, s) in enumerate(ranked[:TOP_N], start=1):
        print(f"  {i}. (score {s:.3f}) {c[:80]}...")


if __name__ == "__main__":
    main()
