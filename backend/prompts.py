from typing import List

from backend.chunker.models import CodeChunk


class PromptBuilder:
    """
    Builds prompts for the LLM using the
    retrieved code chunks.
    """

    @staticmethod
    def build_prompt(
        question: str,
        chunks: List[CodeChunk],
    ) -> str:

        prompt = []

        # ======================================================
        # System Instructions
        # ======================================================

        prompt.append(
            "You are an expert software engineer."
        )

        prompt.append(
            "You are answering questions about a GitHub repository."
        )

        prompt.append(
            "Answer ONLY using the provided code context."
        )

        prompt.append(
            "If the answer is not present in the context, clearly say so."
        )

        prompt.append("")

        # ======================================================
        # Retrieved Context
        # ======================================================

        prompt.append("=" * 80)
        prompt.append("RELEVANT CODE")
        prompt.append("=" * 80)

        for i, chunk in enumerate(chunks, start=1):

            prompt.append("")
            prompt.append(f"Snippet {i}")

            prompt.append(
                f"File: {r'vector_db/langchain/chunks.pkl'}"
            )

            prompt.append(
                f"Type: {chunk.chunk_type.value}"
            )

            prompt.append(
                f"Name: {chunk.qualified_name}"
            )

            if chunk.docstring:

                prompt.append(
                    f"Docstring: {chunk.docstring}"
                )

            prompt.append("")

            prompt.append(chunk.content)

            prompt.append("")

        # ======================================================
        # User Question
        # ======================================================

        prompt.append("=" * 80)
        prompt.append("QUESTION")
        prompt.append("=" * 80)

        prompt.append(question)

        prompt.append("")

        prompt.append(
            "Provide a clear explanation."
        )

        return "\n".join(prompt)