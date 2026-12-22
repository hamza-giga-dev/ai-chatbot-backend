from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import Conversation, Message


async def create(session: AsyncSession) -> Conversation:
    conversation = Conversation()
    session.add(conversation)
    await session.commit()
    return conversation


async def exists(session: AsyncSession, conversation_id: str) -> bool:
    return await session.get(Conversation, conversation_id) is not None


async def list_all(session: AsyncSession):
    result = await session.scalars(select(Conversation).order_by(Conversation.created_at.desc()))
    return result.all()


async def messages(session: AsyncSession, conversation_id: str):
    query = select(Message).where(Message.conversation_id == conversation_id).order_by(Message.id)
    return (await session.scalars(query)).all()


async def save_turn(session: AsyncSession, conversation_id: str, question: str, answer: str):
    session.add(Message(conversation_id=conversation_id, role="user", content=question))
    session.add(Message(conversation_id=conversation_id, role="assistant", content=answer))
    await session.commit()
