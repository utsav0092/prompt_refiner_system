import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env from project root (one level up from backend)
env_path = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found in environment variables")
# Additional configuration settings can be added here as needed