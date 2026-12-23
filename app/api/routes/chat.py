import json

from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse
from langchain_core.messages import AIMessageChunk, HumanMessage
from pydantic import BaseModel, Field

router = APIRouter()

LABELS = {"web_search": "Searching the web", "calculator": "Calculating"}


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    thread_id: str = Field(min_length=1)


def line(**event) -> str:
    """One JSON event per line."""
    return json.dumps(event) + "\n"


@router.post("/chat")
def chat(body: ChatRequest, request: Request):
    graph = request.app.state.graph
    config = {"configurable": {"thread_id": body.thread_id}}
    inputs = {"messages": [HumanMessage(content=body.message)]}

    def generate():
        try:
            for mode, data in graph.stream(
                inputs, config=config, stream_mode=["updates", "messages"]
            ):
                # Answer text
                if mode == "messages":
                    chunk, metadata = data
                    if (
                        metadata.get("langgraph_node") == "model"
                        and isinstance(chunk, AIMessageChunk)
                    ):
                        reason = chunk.response_metadata.get("finish_reason")
                        if reason:
                            finish_reason = reason

                            print(
                                "MODEL FINISH:",
                                reason,
                                "| NODE:",
                                metadata.get("langgraph_node"),
                            )
                        if chunk.text:
                            yield line(type="text", text=chunk.text)
                    continue

                # Tool steps
                for node, update in data.items():
                    if node not in ("model", "tools") or not update:
                        continue
                    for msg in update.get("messages", []):
                        if node == "model":
                            for call in getattr(msg, "tool_calls", []):
                                yield line(
                                    type="step",
                                    id=call["id"],
                                    status="running",
                                    label=LABELS.get(call["name"], call["name"]),
                                    detail=str(next(iter(call["args"].values()), "")),
                                )
                        else:
                            yield line(
                                type="step",
                                id=msg.tool_call_id,
                                status="error" if msg.status == "error" else "done",
                            )
        except Exception as e:
            print("Chat error:", e)
            yield line(
                type="text",
                text="\n\nI couldn't complete that request. Please try again in a minute.",
            )

    return StreamingResponse(generate(), media_type="application/x-ndjson")