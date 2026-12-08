import base64
from functools import lru_cache
from typing import AsyncIterator

import edge_tts
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from starlette.concurrency import run_in_threadpool

from app.audio.text_to_speech import clean_text_for_speech


class ChatRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    thread_id: str = Field(min_length=1, max_length=100)


@lru_cache
def get_agent_service():
    from app.services.agent_service import AgentService

    return AgentService()


app = FastAPI(title="AI Voice Assistant API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
    expose_headers=["X-Assistant-Response"],
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/chat/stream")
async def stream_chat(request: ChatRequest) -> StreamingResponse:
    response_text = await run_in_threadpool(
        get_agent_service().get_response,
        request.text,
        request.thread_id,
    )
    encoded_response = base64.b64encode(
        response_text.encode("utf-8")
    ).decode("ascii")
    speech_text = clean_text_for_speech(response_text)

    async def audio_chunks() -> AsyncIterator[bytes]:
        communicate = edge_tts.Communicate(
            speech_text,
            "en-IN-PrabhatNeural",
        )
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                yield chunk["data"]

    return StreamingResponse(
        audio_chunks(),
        media_type="audio/mpeg",
        headers={"X-Assistant-Response": encoded_response},
    )
