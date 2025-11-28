from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./renitp.db"

    class Config:
        env_file = ".env"

settings = Settings()
