


from datetime import datetime
from logging import Logger
import os
from typing import cast

from rag_profile_matching.app.utils.container import Container
from rag_profile_matching.core.models.file_metadata import FileMetadata, FileType
from rag_profile_matching.core.ports.dir_scanner import DirScanner


class StdDirScanner(DirScanner):

    def __init__(self) -> None:
        super().__init__()
        self.logger = Container.resolve(Logger)

    def list_dir(self, dirpath: str, file_extension: FileType | None) -> list[FileMetadata]:
        try:
            entries = os.listdir(dirpath)
        except FileNotFoundError as e:
            self.logger.error(e)
            return []

        result: list[FileMetadata] = []

        for file in entries:
            if file_extension is not None and not file.endswith(file_extension):
                continue

            path = os.path.join(dirpath, file)
            if not os.path.isfile(path):
                continue

            stat = os.stat(path)

            result.append(
                FileMetadata(
                    name=file,
                    ftype=cast(FileType, file_extension if file_extension else os.path.splitext(file)[1]),
                    modified_date=datetime.fromtimestamp(stat.st_mtime),
                    size=stat.st_size,
                )
            )

        return result