from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()  # exposes OPENAI_API_KEY to the provider SDK


class Settings(BaseSettings):
    llm_model: str = "openai:gpt-4o-mini"
    database_url: str = "sqlite+aiosqlite:///./chatbot.db"
    cors_origins: list[str] = ["http://localhost:3000"]


settings = Settings()
