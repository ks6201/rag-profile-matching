from abc import ABC, abstractmethod

from rag_profile_matching.app.tools.tool_registry import ToolsRegistry
from rag_profile_matching.core.ports.llm.llm_input import LLMInput
from rag_profile_matching.core.ports.llm.llm_response import LLMResponse
from rag_profile_matching.core.types.result import Result


class LLM(ABC):

    def __init__(self, tools_registry: ToolsRegistry):
        self._tools_registry = tools_registry

    @abstractmethod
    def generate(self, llm_input: LLMInput) -> Result[LLMResponse, str]:
        ...

    @abstractmethod
    def close(self):
        ...