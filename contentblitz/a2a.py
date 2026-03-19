from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field

class Artifact(BaseModel):
    type: Literal["research", "blog", "linkedin", "image_prompt", "image_file", "strategy"]
    content: str

class A2AMessage(BaseModel):
    sender: str
    recipient: str
    purpose: str
    payload: Dict[str, Any] = Field(default_factory=dict)
    artifacts: List[Artifact] = Field(default_factory=list)

def handoff(
    sender: str,
    recipient: str,
    purpose: str,
    payload: Dict[str, Any],
    artifacts: Optional[List[Artifact]] = None
) -> A2AMessage:
    """Structured Agent-to-Agent handoff (A2A)."""
    return A2AMessage(
        sender=sender,
        recipient=recipient,
        purpose=purpose,
        payload=payload,
        artifacts=artifacts or [],
    )
