from langgraph.graph import StateGraph

from app.graph.edges import add_edges
from app.graph.nodes import chatbot
from app.graph.state import ChatState

builder = StateGraph(ChatState)
builder.add_node("chatbot", chatbot)
add_edges(builder)
workflow = builder.compile()
