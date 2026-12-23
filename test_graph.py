from langchain_core.messages import HumanMessage
from app.graph.workflow import graph


result = graph.invoke({
    "messages": [
        HumanMessage(content="Hello! Introduce yourself.")
    ]
})

print(result["messages"][-1].content)