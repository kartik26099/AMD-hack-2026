import os
from dotenv import load_dotenv

load_dotenv()
API_URL = os.getenv("LLM_API_URL", "https://openrouter.ai/api/v1/chat/completions")
if API_URL.startswith("https://openrouter.ai/"):
    API_KEY = os.getenv("OPENROUTER_API_KEY") or os.getenv("LLM_API_KEY")
    MODEL_NAME = os.getenv("FACULTY_MODEL") or os.getenv("MODEL_NAME")
    if not MODEL_NAME or MODEL_NAME == "meta-llama/llama-3.1-8b-instruct:free":
        MODEL_NAME = "openrouter/free"
else:
    API_KEY = os.getenv("LLM_API_KEY")
    MODEL_NAME = os.getenv("FACULTY_MODEL") or os.getenv("MODEL_NAME")
