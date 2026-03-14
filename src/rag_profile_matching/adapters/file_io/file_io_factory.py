
from rag_profile_matching.adapters.file_io.binary_io.std_bin_file_io import StdBinFileIO
from rag_profile_matching.adapters.file_io.docx_file_io.python_docx_file_io import PythonDocxFileIO
from rag_profile_matching.adapters.file_io.pdf_file_io.pymupdf_file_io import PyMuPdfFileIO
from rag_profile_matching.adapters.file_io.text_io.std_txt_file_io import StdTextFileIO
from rag_profile_matching.core.models.file_metadata import FileType
from rag_profile_matching.core.ports.file_io import FileIO


class FileIOFactory:

    @staticmethod
    def create(file_ext: FileType) -> FileIO:
        match file_ext:
            case "pdf":
                return PyMuPdfFileIO.create()
            case "docx":
                return PythonDocxFileIO.create()
            case ("txt" | "md"):
                return StdTextFileIO.create()
            case _:
                return StdBinFileIO()