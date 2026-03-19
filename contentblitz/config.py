import os
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv(override=True)

# Load environment variables from .env (if present)
load_dotenv()

@dataclass
class Settings:
    """Runtime configuration (no Perplexity; OpenAI + optional SerpAPI)."""
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    openai_image_model: str = os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-1")
    serpapi_key: str = os.getenv("SERPAPI_API_KEY", "").strip()
    mock_mode: bool = os.getenv("MOCK_MODE", "false").lower() in ("1", "true", "yes")

SETTINGS = Settings()

# Convenience: validate the required OpenAI key early (mirrors the notebook behavior)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY is missing. Put it in your .env file.")
