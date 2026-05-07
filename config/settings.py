import os

API_KEY = os.getenv("GROQ_API_KEY")

HISTORY_DIR = "history"
os.makedirs(HISTORY_DIR, exist_ok=True)

DEFAULT_SYSTEM_PROMPT = "You are a helpful assistant."
