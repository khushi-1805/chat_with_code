from backend.chunker.models import CodeChunk


class EmbeddingFormatter:
    """
    Creates compact embedding text for semantic code retrieval.
    """

    MAX_CODE_CHARS = 1200

    @staticmethod
    def format(chunk: CodeChunk) -> str:

        parts = []

        # --------------------------------------------------
        # Symbol Information
        # --------------------------------------------------

        parts.append(f"Type: {chunk.chunk_type.value}")

        parts.append(f"Name: {chunk.qualified_name}")

        parts.append(f"File: {chunk.path}")

        # --------------------------------------------------
        # Documentation
        # --------------------------------------------------

        if chunk.docstring:
            parts.append(f"Docstring: {chunk.docstring}")

        # --------------------------------------------------
        # Decorators
        # --------------------------------------------------

        if chunk.decorators:
            parts.append(
                "Decorators: "
                + ", ".join(chunk.decorators)
            )

        # --------------------------------------------------
        # Code
        # --------------------------------------------------

        code = chunk.content.strip()

        # Prevent extremely large chunks
        if len(code) > EmbeddingFormatter.MAX_CODE_CHARS:
            code = code[:EmbeddingFormatter.MAX_CODE_CHARS]

        parts.append("Code:")
        parts.append(code)

        return "\n".join(parts)