from pydantic_settings import BaseSettings
from sqlmodel import create_engine, Session

class Settings(BaseSettings):
    database_url: str
    class Config:
        env_file = ".env"

settings = Settings()
engine = create_engine(settings.database_url)

def get_session():
    with Session(engine) as session:
        yield session