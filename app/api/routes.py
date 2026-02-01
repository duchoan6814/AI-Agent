from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from app.services.chat_service import generate_response, GenerateResponseBody


import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/api/chat")
async def chat_stream(body: GenerateResponseBody):
    try:
        return await generate_response(body)
    except Exception as e:

        logger.exception("Error in chat_stream: %s", str(e))
        raise HTTPException(
            status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/api/ping")
async def ping():
    try:
        return {"message": "pong"}
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Internal server error: {str(e)}")
