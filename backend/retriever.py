
from typing import List, Tuple

from backend.chunker.models import CodeChunk
from backend.embeddings.embedder import CodeEmbedder
from backend.embeddings.vector_store import VectorStore


class CodeRetriever:
    """
    Semantic code retriever.

    Responsibilities:
    - Embed user queries
    - Search FAISS
    - Return ranked code chunks
    """

    def __init__(
        self,
        vector_store: VectorStore,
    ):

        self.vector_store = vector_store

        self.embedder = CodeEmbedder()

    # ---------------------------------------------------------

    
    def retrieve(
        self,
        query: str,
        k: int = 5,
    ):

        query_embedding = self.embedder.embed_text(query)

        scores, chunks = self.vector_store.search(
            query_embedding,
            k=5,
        )

        return [
            {
                "score": score,
                "chunk": chunk,
            }
            for score, chunk in zip(scores, chunks)
        ]