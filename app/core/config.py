from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./database.db"
    KEY : str = ""

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

setting = Settings()
