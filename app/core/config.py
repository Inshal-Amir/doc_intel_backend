import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    STORAGE_DIR = os.getenv("STORAGE_DIR", "storage")
    VECTOR_STORE_DIR = os.getenv("VECTOR_STORE_DIR", "vector_store")

    # Ensure directories exist
    os.makedirs(STORAGE_DIR, exist_ok=True)
    os.makedirs(VECTOR_STORE_DIR, exist_ok=True)

settings = Settings()