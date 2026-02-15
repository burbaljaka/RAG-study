"""
Урок 1: FastAPI — эндпоинт /ask вызывает LLM.

Запуск: uvicorn lesson_01_fastapi_agent:app --reload --port 8000
"""

from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

app = FastAPI(title="Agent API")
LLM = ChatOllama(model="qwen2.5:7b", temperature=0.2)


class AskRequest(BaseModel):
    query: str


class AskResponse(BaseModel):
    answer: str


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest) -> AskResponse:
    response = LLM.invoke([HumanMessage(content=req.query)])
    return AskResponse(answer=response.content)
