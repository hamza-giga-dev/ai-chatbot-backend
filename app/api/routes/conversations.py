from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connection import get_session
from app.services import conversation

router = APIRouter(prefix="/conversations")


@router.post("", status_code=201)
async def create(session: AsyncSession = Depends(get_session)):
    return {"id": (await conversation.create(session)).id}


@router.get("")
async def list_conversations(session: AsyncSession = Depends(get_session)):
    return [{"id": c.id, "created_at": c.created_at} for c in await conversation.list_all(session)]


@router.get("/{conversation_id}/messages")
async def get_messages(conversation_id: str, session: AsyncSession = Depends(get_session)):
    if not await conversation.exists(session, conversation_id):
        raise HTTPException(404, "Conversation not found")
    rows = await conversation.messages(session, conversation_id)
    return [{"role": m.role, "content": m.content} for m in rows]
