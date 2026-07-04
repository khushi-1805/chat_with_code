import pickle
from pathlib import Path
from typing import List

import faiss
import numpy as np

from backend.chunker.models import CodeChunk


class VectorStore:
    """
    Stores and retrieves vector embeddings using FAISS.
    """

    def __init__(self, embedding_dimension: int):

        self.dimension = embedding_dimension

        self.index = faiss.IndexFlatIP(
            embedding_dimension
        )

        self.chunks: List[CodeChunk] = []

    def add(
    self,
    embeddings: np.ndarray,
    chunks: List[CodeChunk],
):
      """
      Add embeddings and corresponding chunks.
      """

      self.index.add(embeddings.astype(np.float32))

      self.chunks.extend(chunks)
    # ---------------------------------------------------------

    def save(self, save_directory: str):
        """
        Save the FAISS index and chunk metadata.
        """

        save_path = Path(save_directory)

        save_path.mkdir(parents=True, exist_ok=True)

        # Save FAISS index
        faiss.write_index(
            self.index,
            str(save_path / "faiss.index")
        )

        # Save chunk metadata
        with open(
            save_path / "chunks.pkl",
            "wb"
        ) as f:

            pickle.dump(self.chunks, f)

        print(f"Vector store saved to: {save_path}")
   # ---------------------------------------------------------

    def load(self, save_directory: str):
        """
        Load a FAISS index and chunk metadata.
        """

        save_path = Path(save_directory)

        # Load FAISS index
        self.index = faiss.read_index(
            str(save_path / "faiss.index")
        )

        # Load chunk metadata
        with open(
            save_path / "chunks.pkl",
            "rb"
        ) as f:

            self.chunks = pickle.load(f)

        print(f"Vector store loaded from: {save_path}")
    # ---------------------------------------------------------

    def search(
        self,
        query_embedding: np.ndarray,
        k: int = 5,
    ) -> List[CodeChunk]:
        """
        Search for the most similar code chunks.
        """

        if query_embedding.ndim == 1:
            query_embedding = query_embedding.reshape(1, -1)

        scores, indices = self.index.search(
            query_embedding.astype(np.float32),
            k,
        )

        results = []

        for idx in indices[0]:

            if idx == -1:
                continue

            results.append(self.chunks[idx])

        return results
            