from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "FastAPI REST API"
    app_version: str = "1.0.0"
    debug: bool = True
    database_url: str = "sqlite:///./app.db"
    secret_key: str = "change-this-in-production"

    class Config:
        env_file = ".env"


settings = Settings()
