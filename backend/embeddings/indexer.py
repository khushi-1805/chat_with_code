from typing import List
import numpy as np

from backend.chunker.models import CodeChunk
from backend.embeddings.formatter import EmbeddingFormatter
from backend.embeddings.embedder import CodeEmbedder


class CodeIndexer:
    """
    Converts CodeChunks into vector embeddings.

    Responsibilities:
    - Format chunks
    - Generate embeddings
    - Return embeddings with original chunks
    """

    def __init__(self):

        self.formatter = EmbeddingFormatter()

        self.embedder = CodeEmbedder()

    # ---------------------------------------------------------

    def index(
        self,
        chunks: List[CodeChunk],
    ) -> tuple[np.ndarray, List[CodeChunk]]:

        if not chunks:
            return np.array([]), []

        print(f"Indexing {len(chunks)} chunks...")

        documents = [
        EmbeddingFormatter.format(chunk)
        for chunk in chunks
        ] 

        embeddings = self.embedder.embed_documents(
            documents
        )

        print("Indexing completed.")

        return embeddings, chunks