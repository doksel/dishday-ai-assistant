
from fastapi import FastAPI

app = FastAPI(
    title="Dishday AI Assistant",
    description="AI backend with RAG",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {
        "message": "Dishday AI Assistant is running"
    }


@app.get("/health")
async def health():
    return {
        "status": "ok"
    }
