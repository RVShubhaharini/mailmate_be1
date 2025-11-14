from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "mailmate"

    # add these two lines:
    ENV: str = "development"
    DEBUG: bool = True

    MONGO_URI: str
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 60*24*30

    class Config:
        env_file = ".env"

settings = Settings()
