from typing import Optional
from agents import Runner, SQLiteSession
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from app.agents.chat import chat_agent
from openai.types.responses import ResponseTextDeltaEvent
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine
from agents.extensions.memory.sqlalchemy_session import SQLAlchemySession


class GenerateResponseBody(BaseModel):
    input: str = Field(..., description="The input message from the user.")
    session_id: Optional[str] = Field(
        None, description="Optional session ID for the chat.")


async def generate_response(body: GenerateResponseBody, engine: AsyncEngine) -> StreamingResponse:

    session = None
    if body.session_id is not None:
        session = SQLAlchemySession(
            body.session_id,
            engine=engine,
        )

    result = Runner.run_streamed(
        chat_agent, input=body.input, session=session)

    async def event_stream():
        async for event in result.stream_events():
            if event.type == "raw_response_event":
                if isinstance(event.data, ResponseTextDeltaEvent):
                    yield event.data.delta

    return StreamingResponse(event_stream(), media_type="text/event-stream")
