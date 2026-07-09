from sentence_transformers import SentenceTransformer
import numpy as np


class CodeEmbedder:
    """
    Generates vector embeddings for code chunks and user queries.
    """

    MODEL_NAME = "BAAI/bge-small-en-v1.5"

    def __init__(self):

        print(f"Loading embedding model: {self.MODEL_NAME}")

        self.model = SentenceTransformer(
            self.MODEL_NAME
        )

        print("Embedding model loaded successfully.")

    # ---------------------------------------------------------

    def embed_text(self, text: str):

        text = (
            "Represent this sentence for retrieving relevant code: "
            + text
        )

        embedding = self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        return embedding
    # ---------------------------------------------------------

    def embed_documents(
        self,
        documents: list[str],
    ) -> np.ndarray:
        """
        Generate embeddings for multiple documents.
        """

        embeddings = self.model.encode(
            documents,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=True,
        )

        return embeddings

    # ---------------------------------------------------------

    @property
    def embedding_dimension(self) -> int:
        """
        Return embedding dimension.
        """

        return self.model.get_sentence_embedding_dimension()