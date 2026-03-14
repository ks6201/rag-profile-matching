



from logging import Logger

from rag_profile_matching.adapters.embedding_generator.openai_embedding_generator import OpenAIEmbeddingGenerator
from rag_profile_matching.adapters.llms.openai import OpenAILLM
from rag_profile_matching.adapters.vector_store.pg_vector_store import PGVectorStore
from rag_profile_matching.app.pipeline.pipeline import Pipeline
from rag_profile_matching.app.pipeline.steps.context_assembly_step import ContextAssemblyStep
from rag_profile_matching.app.pipeline.steps.embedding_generation_step import EmbeddingGenStep
from rag_profile_matching.app.pipeline.steps.vector_similarity_search_step import VectorSimilaritySearchStep
from rag_profile_matching.app.ports.console_in import ConsoleIn
from rag_profile_matching.app.ports.console_out import ConsoleOut
from rag_profile_matching.app.profile_matcher import ProfileMatcher
from rag_profile_matching.app.tools.tool_registry import ToolsRegistry
from rag_profile_matching.app.utils import get_prompt_text
from rag_profile_matching.app.utils.bootstrap import bootstrap
from rag_profile_matching.app.utils.container import Container
from rag_profile_matching.configs import register_singletons, register_tools
from rag_profile_matching.app.utils.get_prompt_text import get_prompt_text
from rag_profile_matching.configs.constants import Constants
from rag_profile_matching.configs.logging.logging_config import RPMLogger
from rag_profile_matching.core.ports.llm.llm_input import LLMRole


@bootstrap([
    RPMLogger.init,
    register_singletons,
    register_tools
])
def main():

    logger = Container.resolve(Logger)

    tools_registry = Container.resolve(ToolsRegistry)

    llm = OpenAILLM(tools_registry)
    
    retrieval_pipeline = (
        Pipeline
            .start(EmbeddingGenStep(OpenAIEmbeddingGenerator(), llm))
            .pipe(VectorSimilaritySearchStep(PGVectorStore()))
            .pipe(ContextAssemblyStep())
    )

    cin = Container.resolve(ConsoleIn)
    cout = Container.resolve(ConsoleOut)


    profile_matcher = ProfileMatcher(
        llm, 
        cout
    )

    while True:
        try:
            user_query = cin.read_line(
                get_prompt_text(LLMRole.USER)
            )

            if not user_query.strip() or user_query.lower() in (Constants.QUIT, Constants.EXIT):
                profile_matcher.close()
                break

            context = retrieval_pipeline.run([user_query])

            response = profile_matcher.ask(context, user_query)

            cout.write_block(f"{get_prompt_text(LLMRole.ASSISTANT)}{response}")
        
        except KeyboardInterrupt:
            profile_matcher.close()
            break
        except Exception as e:
            logger.error(f"LLM failure: {e}")
            cout.write_block("An internal error occurred.")
            profile_matcher.close()