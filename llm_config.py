import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from functools import lru_cache

PROJECT_ROOT = Path(__file__).resolve().parent

load_dotenv(PROJECT_ROOT / ".env")

@lru_cache(maxsize=1)
def get_llm():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env")

    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
        max_tokens=8192
    )