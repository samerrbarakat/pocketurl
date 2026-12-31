import os
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = BACKEND_DIR.parent / "frontend"

DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BACKEND_DIR / 'pocketurl.db'}")
BASE_URL = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")
