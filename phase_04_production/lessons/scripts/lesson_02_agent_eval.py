"""
Урок 2: эвал агента — тест-набор и проверка по ключевым словам.
USE_HTTP=True — вызов через HTTP (сервис из урока 1 должен быть запущен).
"""

import json
import urllib.request

USE_HTTP = False

EVAL_CASES = [
    {"query": "Сколько будет 2+2?", "keywords": ["4", "четыре"]},
    {"query": "Назови столицу России.", "keywords": ["Москва", "москва"]},
    {"query": "Что такое RAG?", "keywords": ["retrieval", "документ", "поиск", "контекст"]},
]


def ask_via_http(query: str) -> str:
    req = urllib.request.Request(
        "http://localhost:8000/ask",
        data=json.dumps({"query": query}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode()).get("answer", "")


def ask_via_llm(query: str) -> str:
    from langchain_ollama import ChatOllama
    from langchain_core.messages import HumanMessage
    llm = ChatOllama(model="qwen2.5:7b", temperature=0)
    return llm.invoke([HumanMessage(content=query)]).content


def main() -> None:
    ask_fn = ask_via_http if USE_HTTP else ask_via_llm
    passed = 0
    for i, case in enumerate(EVAL_CASES, 1):
        query = case["query"]
        keywords = case["keywords"]
        answer = ask_fn(query)
        ok = any(kw.lower() in answer.lower() for kw in keywords)
        if ok:
            passed += 1
        print(f"  {i}. {query[:50]}... -> {'OK' if ok else 'FAIL'}")
    total = len(EVAL_CASES)
    print(f"\nИтого: {passed}/{total} ({100 * passed / total:.0f}%)")


if __name__ == "__main__":
    main()
