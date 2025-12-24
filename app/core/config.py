from pydantic_settings import BaseSettings
from pydantic import ValidationError

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Professional Auth Project"
    
    # Security
    SECRET_KEY: str = "9c323b93ce1b8156c3455bff99905a0ac0490d2f63bb2923618d54db4333ff00" # Change this in production!
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Database
    SQLALCHEMY_DATABASE_URI: str = "sqlite:///./sql_app.db"

    class Config:
        case_sensitive = True

settings = Settings()
