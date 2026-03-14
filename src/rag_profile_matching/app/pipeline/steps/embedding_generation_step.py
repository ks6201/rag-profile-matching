
from typing import Any

from rag_profile_matching.adapters.db.models.embedding_1536 import Embedding1536Model
from rag_profile_matching.core.ports.embedding_generator import EmbeddingGenerator
from rag_profile_matching.app.pipeline.step import Step
from rag_profile_matching.core.ports.llm.llm import LLM
from rag_profile_matching.core.ports.llm.llm_input import LLMInput, LLMRole
import json
import re
from typing import Any

EBD_VECTOR = list[float]

class EmbeddingGenStep(Step[list[str], list[Embedding1536Model]]):

    SYSTEM_PROMPT = """
You are a structured information extraction system.

Extract candidate metadata from the provided resume text.

Return JSON only using this schema:

{
  "name": string | null,
  "skills": string[] | null,
  "experience_years": number | null,
  "education": string[] | null
}

Extraction rules:

1. name
- Extract the candidate's full name if it appears in the resume.
- The name usually appears at the beginning or in contact information.

2. skills
- List technical or professional skills explicitly mentioned.
- Do not invent skills.
- If no skills are identifiable, return null.

3. experience_years
- Total years of professional experience if stated explicitly
  (e.g., "5 years experience", "over 10 years").
- If only job dates exist, estimate roughly from them.
- If impossible to determine, return null.

4. education
- List degrees, certifications, or educational qualifications.
- Example: "BSc Computer Science", "MBA", "Cisco CCNA".
- If not present, return null.

Strict output requirements:
- Return JSON only.
- Do not include explanations.
- Do not include markdown.
- Do not include extra fields.
"""

    def __init__(self, generator: EmbeddingGenerator[EBD_VECTOR], llm: LLM) -> None:
        self.llm = llm
        self.ebd_generator = generator

    def _safe_json_parse(self, text: str) -> dict[str, Any]:
        """
        Safely extract JSON from LLM output.
        """
        try:
            return json.loads(text)

        except Exception:
            match = re.search(r"\{.*\}", text, re.DOTALL)

            if match:
                try:
                    return json.loads(match.group())
                except Exception:
                    pass

        return {}

    def _validate_metadata(self, metadata: dict[str, Any]) -> dict[str, Any]:
        """
        Ensure metadata matches expected schema.
        """

        name = metadata.get("name")
        skills = metadata.get("skills")
        experience_years = metadata.get("experience_years")
        education = metadata.get("education")

        return {
            "name": name,
            "skills": skills,
            "experience_years": experience_years,
            "education": education
        }

    def _extract_metadata(self, text: str) -> dict[str, Any]:
        """
        Call LLM to extract metadata.
        """

        prompt = f"""
{self.SYSTEM_PROMPT}

Resume Text:
{text}
"""

        response = self.llm.generate(
            LLMInput(role=LLMRole.USER, content=prompt)
        )

        if response.is_err():
            return {}

        raw_output = response.unwrap().text.strip()

        metadata = self._safe_json_parse(raw_output)

        return self._validate_metadata(metadata)

    def execute(self, input: list[str]) -> list[Embedding1536Model]:

        embeddings: list[Embedding1536Model] = []

        for txt in input:

            metadata = self._extract_metadata(txt)

            vector = self.ebd_generator.generate(txt)

            ebd = Embedding1536Model(
                content=txt,
                embedding=vector,
                metadata_=metadata
            )

            embeddings.append(ebd)

        return embeddings