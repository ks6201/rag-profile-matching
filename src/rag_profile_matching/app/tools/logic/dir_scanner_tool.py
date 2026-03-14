
from typing import Any

from rag_profile_matching.adapters.file_io.file_ext import is_file_ext_supported
from rag_profile_matching.app.tools.tool_response import SuccessResponse, tool_response
from rag_profile_matching.app.tools.tool_types import Tool
from rag_profile_matching.app.utils.container import Container
from rag_profile_matching.core.models.file_metadata import FileMetadata
from rag_profile_matching.core.ports.dir_scanner import DirScanner


@tool_response
def dir_scanner(
    dirpath: str,
    extension: str | None = None
) -> SuccessResponse[list[FileMetadata]]:
    """
    Scan a directory and return metadata for matching files.

    The returned value is a dictionary representation of a
    `SuccessResponse[list[FileMetadata]]` dataclass instance.
    The conversion is performed by the `transform_response` decorator
    using `dataclasses.asdict()`.

    Args:
        dirpath (str):
            Path of the directory to scan.

        extension (str | None, optional):
            Optional file extension filter (e.g., ".txt").
            If provided, only files matching this extension are included.

    Returns:
        dict[str, Any]:
            A dictionary produced from the underlying
            `SuccessResponse[list[FileMetadata]]` dataclass.
            The exact structure depends on the fields defined
            in `SuccessResponse`.

    Raises:
        FileNotFoundError:
            If `dirpath` does not exist.

        PermissionError:
            If access to the directory is denied.
    """
    
    scanner = Container.resolve(DirScanner)

    ext = extension if is_file_ext_supported(extension) else None
    
    result = scanner.list_dir(dirpath, ext)

    resp = SuccessResponse(result)
    return resp


from typing import Any

dir_scanner_tool_schema: dict[str, Any] = {
    "type": "function",
    "name": "dir_scanner_tool",
    "description": (
        "Scan a directory and return metadata for files inside it.\n\n"
        "Use this tool when the user wants to:\n"
        "- List files in a directory\n"
        "- Filter files by extension (e.g., '.txt')\n"
        "- Inspect file metadata\n\n"
        "Requires a directory path. Optionally filters by file extension."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "dirpath": {
                "type": "string",
                "description": "Absolute or relative path of the directory to scan"
            },
            "extension": {
                "type": "string",
                "description": "Optional file extension including leading dot, e.g. '.txt'"
            }
        },
        "required": ["dirpath"]
    }
}

dir_scanner_tool = Tool(dir_scanner, dir_scanner_tool_schema)