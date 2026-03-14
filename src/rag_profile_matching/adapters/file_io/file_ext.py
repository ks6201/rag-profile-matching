
from typing import Any, TypeGuard

from rag_profile_matching.core.models.file_metadata import FileType

from typing import Any, TypeGuard

def is_file_ext_supported(value: Any) -> TypeGuard[FileType]:
    if not isinstance(value, str):
        return False
    try:
        FileType(value)
        return True
    except ValueError:
        return False