from langchain_core.messages import SystemMessage

from app.graph.prompts import SYSTEM_PROMPT
from app.graph.state import ChatState
from app.services.llm import get_llm


async def chatbot(state: ChatState):
    reply = await get_llm().ainvoke([SystemMessage(SYSTEM_PROMPT), *state["messages"]])
    return {"messages": [reply]}
