



from rag_profile_matching.app.pipeline.step import Step


class ChunkingStep(Step[str, list[str]]):

    def __init__(self, chunk_size: int = 300, overlap: int = 50) -> None:
        if overlap >= chunk_size:
            raise ValueError("overlap must be smaller than chunk_size")

        self.CHUNK_SIZE = chunk_size
        self.OVERLAP = overlap

    def execute(self, input: str) -> list[str]:
        words = input.split()

        chunks: list[str] = []
        step = self.CHUNK_SIZE - self.OVERLAP

        for i in range(0, len(words), step):
            chunk_words = words[i:i + self.CHUNK_SIZE]

            if not chunk_words:
                break

            chunks.append(" ".join(chunk_words))

        return chunks