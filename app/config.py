from functools import lru_cache
from pathlib import Path
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

@lru_cache(maxsize=1)
def get_llm():
    return ChatOpenAI(
        model="gpt-4o-mini",
        api_key=os.getenv("OPENAI_API_KEY"),
    )