from agents import Runner
from fastapi.responses import StreamingResponse
from app.agents.chat import chat_agent
from openai.types.responses import ResponseTextDeltaEvent


async def generate_response():
    result = Runner.run_streamed(
        chat_agent, input="Hello, how can I help you?")

    async def event_stream():
        async for event in result.stream_events():
            if event.type == "raw_response_event":
                if isinstance(event.data, ResponseTextDeltaEvent):
                    yield event.data.delta

    return StreamingResponse(event_stream(), media_type="text/event-stream")
