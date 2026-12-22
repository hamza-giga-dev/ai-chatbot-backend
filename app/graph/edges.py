from langgraph.graph import END, START, StateGraph


def add_edges(graph: StateGraph):
    graph.add_edge(START, "chatbot")
    graph.add_edge("chatbot", END)
