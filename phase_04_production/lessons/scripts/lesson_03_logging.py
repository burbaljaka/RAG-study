"""
Урок 3: логирование вызовов в JSONL (trace_id, тип, payload).
"""

import json
import uuid
from pathlib import Path

LOG_PATH = Path(__file__).parent / "agent_trace.jsonl"


def log_event(trace_id: str, event_type: str, payload: dict) -> None:
    line = json.dumps({"trace_id": trace_id, "type": event_type, **payload}, ensure_ascii=False) + "\n"
    if LOG_PATH.exists():
        LOG_PATH.write_text(LOG_PATH.read_text(encoding="utf-8") + line, encoding="utf-8")
    else:
        LOG_PATH.write_text(line, encoding="utf-8")


def main() -> None:
    trace_id = str(uuid.uuid4())[:8]
    log_event(trace_id, "llm_in", {"prompt_preview": "User: Сколько будет 2+2?", "model": "qwen2.5:7b"})
    answer = "2+2 равно 4."
    log_event(trace_id, "llm_out", {"response_preview": answer[:100], "length": len(answer)})
    log_event(trace_id, "tool_call", {"name": "multiply", "args": {"a": 2, "b": 2}, "result": 4})
    print("Логи записаны в", LOG_PATH)
    print(LOG_PATH.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
