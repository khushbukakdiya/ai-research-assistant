from fastapi import FastAPI
from pydantic import BaseModel
import asyncio
from app.rag_chain import create_rag_chain

app = FastAPI()

qa_chain = create_rag_chain()


class Question(BaseModel):
    question: str


async def run_llm(question: str):
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(None, qa_chain.invoke, question)
    return result


@app.post("/ask")
async def ask_question(q: Question):

    answer = await run_llm(q.question)

    return {
       # "question": q.question,
        "answer": answer
    }