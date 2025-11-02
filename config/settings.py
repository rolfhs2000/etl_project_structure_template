import os
from dotenv import load_dotenv

load_dotenv()

# --- Cấu hình API YouTube ---
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
YOUTUBE_API_V3 = os.getenv("YOUTUBE_API_V3")

# --- Cấu hình Database ---
DB_URL= os.getenv("DB_URL")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_DATABASE = os.getenv("DB_DATABASE")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Kiểm tra KEY
if not YOUTUBE_API_KEY:
    raise EnvironmentError("YOUTUBE_API_KEY not found in .env file.")
