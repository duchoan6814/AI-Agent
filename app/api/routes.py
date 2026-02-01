from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from app.services.chat_service import generate_response, GenerateResponseBody
from app.configs import DATABASE_URL
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine


import logging

logger = logging.getLogger(__name__)

router = APIRouter()


async def get_engine():
    database_url = DATABASE_URL
    if not database_url:
        raise HTTPException(status_code=500, detail="DATABASE_URL is not set")
    engine = create_async_engine(database_url)
    try:
        yield engine
    finally:
        await engine.dispose()


@router.post("/api/chat")
async def chat_stream(body: GenerateResponseBody, engine=Depends(get_engine)) -> StreamingResponse:
    try:
        return await generate_response(body, engine)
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
