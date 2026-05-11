import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///clientsync.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Scheduler
    SCHEDULER_API_ENABLED = False
    JOBS = [
        {
            "id": "auto_sync",
            "func": "app.services.sync_service:run_sync",
            "trigger": "interval",
            "minutes": 5,
        }
    ]