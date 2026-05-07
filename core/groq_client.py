from groq import Groq
from config.settings import API_KEY

if not API_KEY:
    raise RuntimeError("Set GROQ_API_KEY environment variable.")

client = Groq(api_key=API_KEY)
