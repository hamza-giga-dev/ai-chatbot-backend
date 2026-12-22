# AI Chatbot Backend

FastAPI, LangGraph, SQLite. Python 3.11+.

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env      # add OPENAI_API_KEY
    uvicorn app.main:app --reload

API docs: http://localhost:8000/docs
Tests: `python -m pytest`

No authentication or rate limiting yet: add both before deploying publicly.
