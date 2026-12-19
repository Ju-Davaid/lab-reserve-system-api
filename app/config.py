"""应用配置，基于 pydantic-settings 从环境变量 / .env 读取。"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Lab Reserve System API"
    host: str = "127.0.0.1"
    port: int = 8000
    environment: str = "development"
    database_url: str = ""


settings = Settings()
