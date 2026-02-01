import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your_openai_key")
PERMANENT_BEARER_TOKEN = os.getenv(
    "PERMANENT_BEARER_TOKEN", "your_permanent_token")
