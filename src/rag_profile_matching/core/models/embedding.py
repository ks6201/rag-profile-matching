


from dataclasses import dataclass
from datetime import datetime
from typing import Any

from rag_profile_matching.app.pipeline.steps.embedding_generation_step import EBD_VECTOR


@dataclass
class EmbeddingBase:
    content: str
    embedding: EBD_VECTOR
    metadata: dict[str, Any]

@dataclass
class InsertEmbeddingModel(EmbeddingBase):
    ...

@dataclass
class EmbeddingModel(EmbeddingBase):
    id: str
    created_at: datetime