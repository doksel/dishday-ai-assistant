from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from app.api.ai import router as ai_router
from app.api.recipes import router as recipes_router

app = FastAPI(
    title="Dishday AI Assistant",
    description="AI backend with RAG",
    version="0.3.0"
)

@app.get("/")
async def root():
    return {"message": "Dishday AI is running"}

@app.get("/health")
async def health():
    return {"status": "ok"}

app.include_router(ai_router)
app.include_router(recipes_router)