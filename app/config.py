from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "ansys-agent-service"
    sqlite_path: str = "data/knowledge.db"


settings = Settings()
