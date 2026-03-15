import os

class Settings:
    PROJECT_NAME: str = "Deribit Tracker"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://user:password@db:5432/deribit_db")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://redis:6379/0")

settings = Settings()