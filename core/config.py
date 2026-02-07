from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "FastAPI Versioning"
    debug: bool = True

settings = Settings()
