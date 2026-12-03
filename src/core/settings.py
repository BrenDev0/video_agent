from pydantic_settings import BaseSettings, SettingsConfigDict

class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env'
    )

    ALLOWED_ORIGINS: list = ["http://localhost:8000"]

    DATABASE_URL: str
    OPENAI_API_KEY: str



settings = AppSettings()