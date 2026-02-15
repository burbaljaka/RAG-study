"""
Урок 4: вызов LLM с таймаутом и retry.
"""

from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

TIMEOUT_SEC = 60
MAX_RETRIES = 2


def call_llm() -> str:
    llm = ChatOllama(model="qwen2.5:7b", temperature=0)
    return llm.invoke([HumanMessage(content="Скажи 2+2.")]).content


def main() -> None:
    with ThreadPoolExecutor(max_workers=1) as ex:
        for attempt in range(MAX_RETRIES):
            try:
                future = ex.submit(call_llm)
                result = future.result(timeout=TIMEOUT_SEC)
                print("Ответ:", result)
                return
            except FuturesTimeoutError:
                print(f"Попытка {attempt + 1}: таймаут {TIMEOUT_SEC}с")
            except Exception as e:
                print(f"Попытка {attempt + 1}: ошибка {e}")
        print("Не удалось после", MAX_RETRIES, "попыток.")


if __name__ == "__main__":
    main()
