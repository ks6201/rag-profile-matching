import os
from typing import Any

from rag_profile_matching.adapters.embedding_generator.openai_embedding_generator import OpenAIEmbeddingGenerator
from rag_profile_matching.adapters.llms.openai import OpenAILLM
from rag_profile_matching.adapters.vector_store.pg_vector_store import PGVectorStore
from rag_profile_matching.app.pipeline.pipeline import Pipeline
from rag_profile_matching.app.pipeline.steps.chunking_step import ChunkingStep
from rag_profile_matching.app.pipeline.steps.embedding_generation_step import EmbeddingGenStep
from rag_profile_matching.app.pipeline.steps.extract_data_step import ExtractDataStep
from rag_profile_matching.app.pipeline.steps.save_vectors_step import SaveVectorStep
from rag_profile_matching.app.tools.tool_registry import ToolsRegistry
from rag_profile_matching.app.utils.bootstrap import bootstrap
from rag_profile_matching.app.utils.container import Container
from rag_profile_matching.configs import register_singletons, register_tools
from rag_profile_matching.configs.constants import Constants
from rag_profile_matching.configs.logging.logging_config import RPMLogger
from concurrent.futures import ThreadPoolExecutor

def handle_resume_categorized_dirs(
        ingestion_pipeline: Pipeline[Any, Any],
        resumes_dir_path: str, 
        resume_categorized_dir_name: str, 
        resume_categorized_dir_path: str
):
    resumes = os.listdir(resume_categorized_dir_path)

    for resume in resumes:
        filepath = os.path.join(resumes_dir_path, resume_categorized_dir_name, resume)
        print(f"Processing file: {resume}")
        ingestion_pipeline.run(filepath)


@bootstrap([
    RPMLogger.init,
    register_singletons,
    register_tools
])
def main():
    tools_registry = Container.resolve(ToolsRegistry)

    ingestion_pipeline = (
        Pipeline
            .start(ExtractDataStep())
            .pipe(ChunkingStep())
            .pipe(EmbeddingGenStep(OpenAIEmbeddingGenerator(), OpenAILLM(tools_registry)))
            .pipe(SaveVectorStep(PGVectorStore()))
    )

    resumes_dir_path = os.path.join(os.getcwd(), Constants.RESUMES_DIR_PATH)
    resume_categorized_dirs = os.listdir(resumes_dir_path)

    print("Ingesting...")
    with ThreadPoolExecutor(max_workers=Constants.INGESTION_MAX_WORKERS) as executor:
        for resume_categorized_dir_name in resume_categorized_dirs:
            resume_categorized_dir_path = os.path.join(
                resumes_dir_path,
                resume_categorized_dir_name
            )

            executor.submit(
                handle_resume_categorized_dirs,
                ingestion_pipeline,
                resumes_dir_path,
                resume_categorized_dir_name,
                resume_categorized_dir_path
            )

    print("Ingesting Completed.")