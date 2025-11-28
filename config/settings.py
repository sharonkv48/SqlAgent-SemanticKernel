import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    SQLITE_DB_PATH = os.getenv("SQLITE_DB_PATH", "data/db.sqlite")
    GEMINI_MODEL_ID = os.getenv("GEMINI_MODEL_ID", "gemini-flash-lite-latest")
    
    # Ensure absolute path for DB
    BASE_DIR = Path(__file__).parent.parent
    DB_FULL_PATH = BASE_DIR / SQLITE_DB_PATH

settings = Settings()

if not settings.GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is missing in .env file")