"""
Урок 3: chunking — разбиение текста на чанки разными стратегиями.

Установка: pip install langchain-text-splitters
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter, CharacterTextSplitter

SAMPLE_TEXT = """
RAG (Retrieval-Augmented Generation) — это подход, при котором ответ модели дополняется релевантными фрагментами из базы документов.

Сначала по запросу пользователя ищут похожие по смыслу куски текста. Для этого текст заранее разбивают на чанки и превращают в эмбеддинги. Поиск возвращает несколько наиболее подходящих чанков.

Затем эти чанки подставляют в промпт к большой языковой модели вместе с вопросом. Модель генерирует ответ, опираясь на контекст, а не только на свои знания.

Качество RAG сильно зависит от того, как разбиты документы: слишком мелкие чанки теряют контекст, слишком крупные смешивают разные темы и ухудшают точность поиска.
""".strip()

CHUNK_SIZE = 400
CHUNK_OVERLAP = 40


def main() -> None:
    # Стратегия 1: рекурсивно по разделителям (\n\n, \n, пробел)
    splitter_recursive = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""],
    )
    chunks_recursive = splitter_recursive.split_text(SAMPLE_TEXT)
    print(f"--- RecursiveCharacterTextSplitter (chunk_size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP}) ---")
    print(f"Чанков: {len(chunks_recursive)}\n")
    for i, c in enumerate(chunks_recursive[:2], start=1):
        print(f"Чанк {i} ({len(c)} симв.): {c[:120]}...\n" if len(c) > 120 else f"Чанк {i} ({len(c)} симв.): {c}\n")

    # Стратегия 2: по абзацам (двойной перенос строки)
    splitter_char = CharacterTextSplitter(
        separator="\n\n",
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    chunks_char = splitter_char.split_text(SAMPLE_TEXT)
    print(f"--- CharacterTextSplitter (по \\n\\n, chunk_size={CHUNK_SIZE}) ---")
    print(f"Чанков: {len(chunks_char)}\n")
    for i, c in enumerate(chunks_char[:2], start=1):
        preview = (c[:120] + "...") if len(c) > 120 else c
        print(f"Чанк {i} ({len(c)} симв.): {preview}\n")


if __name__ == "__main__":
    main()
