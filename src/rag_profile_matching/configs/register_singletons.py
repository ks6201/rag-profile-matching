



from rag_profile_matching.adapters.console._in.prompt_toolkit_console_in import PromptToolKitConsoleIn
from rag_profile_matching.adapters.console.out.markdown_console_out import MarkdownConsoleOut
from rag_profile_matching.adapters.db.db import Database
from rag_profile_matching.adapters.dir_scanner.std_dir_scanner import StdDirScanner
from rag_profile_matching.adapters.file_content_searcher.std_file_content_searcher import StdFileContentSearch
from rag_profile_matching.adapters.file_io.file_io_factory import FileIOFactory
from rag_profile_matching.app.ports.console_in import ConsoleIn
from rag_profile_matching.app.ports.console_out import ConsoleOut
from rag_profile_matching.app.tools.tool_registry import ToolsRegistry
from rag_profile_matching.app.utils.container import Container
from rag_profile_matching.configs.envs import Env
from rag_profile_matching.core.ports.dir_scanner import DirScanner
from rag_profile_matching.core.ports.file_content_searcher.file_content_searcher import FileContentSearcher


def register_singletons():

    Container.singleton(
        Env,
        lambda: Env()
    )

    Container.singleton(
        Database,
        lambda: Database()
    )

    Container.singleton(
        DirScanner, 
        lambda: StdDirScanner()
    )

    Container.singleton(
        FileIOFactory,
        lambda: FileIOFactory
    )

    Container.singleton(
        FileContentSearcher,
        lambda: StdFileContentSearch()
    )

    Container.singleton(
        ConsoleIn,
        lambda: PromptToolKitConsoleIn()
    )

    Container.singleton(
        ConsoleOut,
        lambda: MarkdownConsoleOut()
    )

    Container.singleton(
        ToolsRegistry,
        lambda: ToolsRegistry()
    )