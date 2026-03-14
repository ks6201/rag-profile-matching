




from dataclasses import dataclass

@dataclass(frozen=True)
class Constants:
    QUIT = "quit"
    EXIT = "exit"
    INGESTION_MAX_WORKERS = 4
    LOGGER_NAME = "rpm-logger"
    LOGS_PATH = "logs/prompt.log"
    RESUMES_DIR_PATH = "src/rag_profile_matching/resumes"
    GOOGLE_API_KEY_ENV = "GOOGLE_API_KEY"
    OPENAI_API_KEY_ENV = "OPENAI_API_KEY"