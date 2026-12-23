import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

from app.graph.state import ChatState

load_dotenv()

llm = ChatGroq(
    model= os.environ.get("GROQ_MODEL"),
    temperature=0.7,
    max_tokens=900,
)


def chatbot_node(state: ChatState):

    system_message = SystemMessage(
        content="You are a helpful AI assistant."
    )

    messages = [system_message, *state["messages"]]

    response = llm.invoke(messages)

    return {
        "messages": [response]
    }