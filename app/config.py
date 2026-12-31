from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    llm_base_url: str = "http://127.0.0.1:31415/v1"
    llm_api_key: str = ""
    llm_model: str = "auto"

    chroma_dir: str = "storage/chroma"
    collection_name: str = "knowledge_base"
    data_dir: str = "data"

    chunk_size: int = 800
    chunk_overlap: int = 120
    top_k: int = 4
    temperature: float = 0.0


settings = Settings()
