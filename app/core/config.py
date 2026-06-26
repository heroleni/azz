import os

class Settings:
    APP_NAME: str = "azz"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./app.db")

settings = Settings()
