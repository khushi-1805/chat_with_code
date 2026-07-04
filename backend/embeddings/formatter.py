from backend.chunker.models import CodeChunk


class EmbeddingFormatter:
    """
    Formats a CodeChunk into a rich text document that is used
    for generating vector embeddings.
    """

    @staticmethod
    def format(chunk: CodeChunk) -> str:

        sections = []

        # ==========================================================
        # Document Header
        # ==========================================================

        sections.append("=" * 60)
        sections.append("ChatWithCode Embedding Document v1")
        sections.append("=" * 60)
        sections.append("")

        # ==========================================================
        # Repository Information
        # ==========================================================

        sections.append("=" * 60)
        sections.append("Repository Information")
        sections.append("=" * 60)

        sections.append(f"Repository      : {chunk.repository}")
        sections.append(f"File            : {chunk.path}")
        sections.append(f"Language        : {chunk.language}")
        sections.append(f"Type            : {chunk.chunk_type.value}")
        sections.append(f"Qualified Name  : {chunk.qualified_name}")

        if chunk.parent_symbol:
            sections.append(f"Parent Symbol   : {chunk.parent_symbol}")

        sections.append(
            f"Source Lines    : {chunk.start_line}-{chunk.end_line}"
        )

        sections.append("")

        # ==========================================================
        # Documentation
        # ==========================================================

        if chunk.docstring:

            sections.append("=" * 60)
            sections.append("Documentation")
            sections.append("=" * 60)

            sections.append(chunk.docstring)
            sections.append("")

        # ==========================================================
        # Decorators
        # ==========================================================

        if chunk.decorators:

            sections.append("=" * 60)
            sections.append("Decorators")
            sections.append("=" * 60)

            for decorator in chunk.decorators:
                sections.append(f"- {decorator}")

            sections.append("")

        # ==========================================================
        # Source Code
        # ==========================================================

        sections.append("=" * 60)
        sections.append("Implementation")
        sections.append("=" * 60)

        sections.append(chunk.content)

        return "\n".join(sections)