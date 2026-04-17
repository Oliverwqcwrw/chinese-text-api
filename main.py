from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
import httpx
import os

app = FastAPI(title="中文AI文本工具 API", version="1.0.0")

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

class TextRequest(BaseModel):
    text: str

async def call_groq(system_prompt: str, user_text: str) -> str:
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            GROQ_URL,
            headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"},
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_text}
                ],
                "max_tokens": 1024
            }
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]

@app.get("/")
def root():
    return {"status": "ok", "service": "中文AI文本工具 API"}

@app.post("/polish")
async def polish(req: TextRequest):
    result = await call_groq(
        "你是专业的中文编辑。请对用户提供的文本进行润色，使其更加流畅、专业。只输出润色后的文本，不要解释。",
        req.text
    )
    return {"result": result}

@app.post("/summarize")
async def summarize(req: TextRequest):
    result = await call_groq(
        "你是专业的中文摘要师。请将用户提供的文章提炼成3-5句话的摘要，抓住核心要点。只输出摘要内容。",
        req.text
    )
    return {"result": result}

@app.post("/title")
async def title(req: TextRequest):
    result = await call_groq(
        "你是专业的中文标题创作者。根据用户提供的文章内容，生成5个吸引眼球的标题，每行一个，用数字编号。",
        req.text
    )
    return {"result": result}

@app.post("/sentiment")
async def sentiment(req: TextRequest):
    result = await call_groq(
        "你是情感分析专家。分析用户文本的情感倾向，输出JSON格式：{\"sentiment\": \"正面/负面/中性\", \"score\": 0-100, \"reason\": \"简短理由\"}。只输出JSON，不要其他内容。",
        req.text
    )
    return {"result": result}
