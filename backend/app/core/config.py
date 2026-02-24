from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Financial Advisor Assistant"
    env: str = "dev"
    data_dir: Path = Path("data")
    upload_dir: Path = Path("data/uploads")
    index_dir: Path = Path("data/index")
    audit_log_path: Path = Path("data/audit_log.jsonl")
    embedding_model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
    llm_model_name: str = "google/flan-t5-small"
    max_chunk_chars: int = 700
    chunk_overlap: int = 120

    model_config = SettingsConfigDict(env_prefix="APP_", env_file=".env", extra="ignore")


settings = Settings()
for required in [settings.data_dir, settings.upload_dir, settings.index_dir]:
    required.mkdir(parents=True, exist_ok=True)
