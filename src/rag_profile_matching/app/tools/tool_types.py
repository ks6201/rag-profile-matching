


from dataclasses import dataclass
from typing import Any, Callable

from rag_profile_matching.app.tools.tool_response import ToolResponse


type ToolFn = Callable[..., ToolResponse]
type ToolSchema = dict[str, Any]

@dataclass
class Tool:
    tool_fn: ToolFn
    tool_schema: ToolSchema

type Tools = tuple[Tool, ...]