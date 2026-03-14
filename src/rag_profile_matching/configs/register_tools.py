

from rag_profile_matching.app.tools import (
    read_file_tool,
    write_file_tool,
    get_supported_file_io_types_tool,

    dir_scanner_tool,
    file_content_searcher_tool,
)
from rag_profile_matching.app.utils.container import Container
from rag_profile_matching.app.tools.tool_registry import ToolsRegistry

def register_tools():
    registry = Container.resolve(ToolsRegistry)

    registry.register_m([
        read_file_tool,
        write_file_tool,
        get_supported_file_io_types_tool
    ])


    registry.register(dir_scanner_tool)

    registry.register(file_content_searcher_tool)
