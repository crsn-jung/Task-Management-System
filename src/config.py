import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = os.getenv("PROJECT_NAME", "AI Task Manager")
    VERSION: str = "1.0.0"
    DB_FILE_PATH: str = os.getenv("DB_FILE_PATH", "tasks_data.json")

settings = Settings()