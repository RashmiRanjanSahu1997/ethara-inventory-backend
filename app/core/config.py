from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Ethara Inventory Management"
    environment: str = "development"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/ethara_inventory"
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    low_stock_threshold: int = 10

    model_config = SettingsConfigDict(env_file=".env", env_prefix="ETHARA_")


@lru_cache
def get_settings() -> Settings:
    return Settings()
