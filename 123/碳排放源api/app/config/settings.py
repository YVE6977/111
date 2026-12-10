from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    app_name: str = "ESG AI 設備排放源辨識服務"
    app_version: str = "0.1.0"
    environment: str = "development"
    database_url: str = "sqlite:///./data/esg.db"
    openai_api_key: Optional[str] = None
    openai_model: str = "gpt-5.6-luna"
    openai_vector_store_id: Optional[str] = None
    max_tokens_per_turn: int = 2000
    knowledge_max_upload_size_mb: int = 20

    model_config = SettingsConfigDict(
        env_file=(str(PROJECT_ROOT / ".env"), str(PROJECT_ROOT / "碳排放源api" / ".env")),
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
