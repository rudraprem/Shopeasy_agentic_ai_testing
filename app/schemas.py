from dataclasses import dataclass, field
from typing import Any

@dataclass
class ToolCall:
    name: str
    arguments: dict[str, Any]
    call_id: str = "mock-call"

@dataclass
class ModelTurn:
    text: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    input_tokens: int | None = None
    output_tokens: int | None = None

@dataclass
class AgentResult:
    answer: str
    tool_calls: list[dict] = field(default_factory=list)
    retrieved_chunks: list[str] = field(default_factory=list)
    input_tokens: int | None = None
    output_tokens: int | None = None
    estimated_tokens: int = 0
    model: str = "unknown"
    trace: list[dict] = field(default_factory=list)
