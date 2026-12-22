from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.database.connection import SessionLocal
from app.graph.workflow import workflow
from app.schemas.chat import ChatRequest
from app.services import conversation

router = APIRouter()


@router.post("/chat")
async def chat(request: ChatRequest):
    conversation_id = request.conversation_id
    if conversation_id:
        async with SessionLocal() as session:
            if not await conversation.exists(session, conversation_id):
                raise HTTPException(404, "Conversation not found")

    async def stream():
        parts: list[str] = []
        state = {"messages": [m.model_dump() for m in request.messages]}
        async for chunk, _ in workflow.astream(state, stream_mode="messages"):
            if chunk.text:
                parts.append(chunk.text)
                yield chunk.text
        if conversation_id:
            async with SessionLocal() as session:
                await conversation.save_turn(
                    session, conversation_id, request.messages[-1].content, "".join(parts)
                )

    return StreamingResponse(stream(), media_type="text/plain; charset=utf-8")
