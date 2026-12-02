import logging

from fastapi import APIRouter, HTTPException
from openai import APIConnectionError, APIStatusError, RateLimitError

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.ai_service import AIService


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

ai_service = AIService()


@router.post("/ask", response_model=ChatResponse)
async def ask_ai(request: ChatRequest):
    try:
        answer = await ai_service.ask(request.question)

        return ChatResponse(
            question=request.question,
            answer=answer
        )

    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="AI service rate limit exceeded"
        )

    except APIConnectionError:
        raise HTTPException(
            status_code=503,
            detail="AI service is unavailable"
        )

    except APIStatusError as error:
        logger.error(
            "AI API error: status=%s request_id=%s",
            error.status_code,
            error.request_id
        )

        raise HTTPException(
            status_code=502,
            detail="AI service request failed"
        )