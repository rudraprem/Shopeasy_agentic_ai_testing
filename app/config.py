import os
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()

@dataclass(frozen=True)
class Settings:
    mode: str = os.getenv("AGENT_MODE", "live").lower()
    api_key: str = os.getenv("ANTHROPIC_API_KEY", "ANTHROPIC_API_KEY")
    model: str = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6")
    max_tool_rounds: int = int(os.getenv("MAX_TOOL_ROUNDS", "4"))

settings = Settings()
