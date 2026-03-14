from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "SGAI API"
    environment: str = "dev"
    database_url: str = "postgresql+psycopg://sgai:sgai@localhost:5432/sgai"
    cors_origins: list[str] = ["http://localhost:3000"]
    entra_tenant_id: str | None = None
    entra_client_id: str | None = None

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: str | list[str]):
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


settings = Settings()
