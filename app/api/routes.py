from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel


import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/api/ping")
async def generate_response():
    try:
        return {"message": "pong"}
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Internal server error: {str(e)}")
