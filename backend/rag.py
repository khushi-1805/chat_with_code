from backend.retriever import CodeRetriever
from backend.prompts import PromptBuilder
from backend.llm import GeminiLLM


class CodeRAG:
    """
    End-to-end RAG pipeline.

    Responsibilities:
    - Retrieve relevant code
    - Build prompt
    - Generate answer
    """

    def __init__(
        self,
        retriever: CodeRetriever,
    ):

        self.retriever = retriever

        self.llm = GeminiLLM()

    # ---------------------------------------------------------

    def ask(
        self,
        question: str,
        k: int = 5,
    ) -> str:

        # ---------------------------------------------
        # Retrieve relevant code
        # ---------------------------------------------

        results = self.retriever.retrieve(
            question,
            k=k,
        )
        print(f"Retrieved {len(results)} chunks")

        for result in results:
            print(result["score"])
            print(result["chunk"].qualified_name)
        chunks = [
            result["chunk"]
            for result in results
        ]

        # ---------------------------------------------
        # Build prompt
        # ---------------------------------------------

        prompt = PromptBuilder.build_prompt(
            question=question,
            chunks=chunks,
        )

        # ---------------------------------------------
        # Generate answer
        # ---------------------------------------------

        answer = self.llm.generate(
            prompt
        )

        return answer