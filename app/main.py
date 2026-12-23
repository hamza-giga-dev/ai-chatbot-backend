import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langgraph.checkpoint.postgres import PostgresSaver

from app.api.routes.chat import router as chat_router
from app.graph.workflow import build_agent

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


@asynccontextmanager
async def lifespan(app: FastAPI):

    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is not configured.")

    with PostgresSaver.from_conn_string(DATABASE_URL) as checkpointer:

        checkpointer.setup()

        app.state.graph = build_agent(checkpointer)

        yield


app = FastAPI(
    title="Chatbot API",
    description="An API for a chatbot using LangChain and Groq.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router, prefix="/api", tags=["Chat"])


@app.get("/")
def root():
    return {"message": "AI Chatbot API is running"}