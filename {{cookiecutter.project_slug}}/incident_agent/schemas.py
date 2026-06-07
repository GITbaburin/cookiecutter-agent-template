from pydantic import BaseModel
from typing import Any

class Incident(BaseModel):
    id: str
    title: str
    description: str
    severity: str

class ToolCall(BaseModel):
    name: str
    input: dict[str, Any]

class ToolResult(BaseModel):
    tool_use_id: str
    content: str
