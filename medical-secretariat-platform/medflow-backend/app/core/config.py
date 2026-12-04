import os
try:
    from pydantic_settings import BaseSettings, SettingsConfigDict
    _has_pydantic_settings = True
except ImportError:
    _has_pydantic_settings = False
    try:
        from pydantic import BaseSettings
    except ImportError:
        from pydantic.v1 import BaseSettings

from pydantic import Field, ConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str = Field(default="postgresql+asyncpg://[REDACTED]:[REDACTED]@127.0.0.1:5432/medflow")
    MINIO_ENDPOINT: str = Field(default="localhost:9000")
    MINIO_ACCESS_KEY: str = Field(default="minioadmin")
    MINIO_SECRET_KEY: str = Field(default="minioadmin")
    MINIO_BUCKET: str = Field(default="medflow-documents")
    JWT_SECRET_KEY: str = Field(default="medflow_secret_jwt_key_2026_key")
    JWT_ALGORITHM: str = Field(default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60)

    EMAIL_HOST: str = Field(default="smtp.gmail.com")
    EMAIL_PORT: int = Field(default=587)
    EMAIL_USER: str = Field(default="medflow@gmail.com")
    EMAIL_PASSWORD: str = Field(default="app-password-secret")

    if _has_pydantic_settings:
        model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    else:
        model_config = ConfigDict(extra="ignore")


settings = Settings()

