
from typing import Protocol, runtime_checkable

from rag_profile_matching.core.models.file_metadata import FileMetadata, FileType


@runtime_checkable
class DirScanner(Protocol):

    def list_dir(self, dirpath: str, file_extension: FileType | None) -> list[FileMetadata]:
        ...