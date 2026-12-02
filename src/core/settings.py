from pydantic_settings import BaseSettings, SettingsConfigDict

class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env'
    )

    OPENAI_API_KEY: str

    ALLOWED_ORIGINS: list = ["localhost:8000"]



settings = AppSettings()