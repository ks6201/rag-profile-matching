


from logging import Logger
import sys

from rag_profile_matching.app.ports.console_out import ConsoleOut
from rag_profile_matching.app.utils.container import Container
from rag_profile_matching.configs.system_prompt import RAG_PROFILE_MATCHER_PROMPT
from rag_profile_matching.core.ports.llm.llm import LLM
from rag_profile_matching.core.ports.llm.llm_input import LLMInput, LLMRole


class ProfileMatcher:
    def __init__(
        self,
        llm: LLM,
        console: ConsoleOut
    ) -> None:
        self.logger = Container.resolve(Logger)

        self.__llm = llm
        self.__console = console

        self.logger.info(
            "Initializing Profile Matcher...",
            extra={"console": True}
        )

        self.__llm.generate(
            LLMInput(
                role=LLMRole.ASSISTANT,
                content=RAG_PROFILE_MATCHER_PROMPT
            )
        )

        self.__console.clear_screen()

    def ask(self, context: str, query: str) -> str:
        prompt_sections = [
            f"context:\n{context}",
            f"user_prompt (question):\n{query}"
        ]

        prompt = "\n\n".join(prompt_sections)

        llm_input = LLMInput(
            role=LLMRole.USER,
            content=prompt
        )

        result = self.__llm.generate(llm_input)

        if result.is_err():
            err = result.unwrap_err()

            self.__console.write_error_block(err)
            self.__console.write_line("Quitting...")

            self.close()
            sys.exit(1)

        llm_resp = result.unwrap()

        self.logger.info(f"Input token used {llm_resp.input_tokens}")
        self.logger.info(f"Output token used {llm_resp.output_tokens}")

        return llm_resp.text

    def close(self):
        self.__llm.close()