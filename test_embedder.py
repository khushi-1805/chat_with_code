from backend.embeddings.embedder import CodeEmbedder
from backend.embeddings.formatter import EmbeddingFormatter
from backend.code_parser import CodeParser
from backend.chunker.python_chunker import PythonChunker

parser = CodeParser()

documents = parser.parse_repository("repos/langchain")

chunker = PythonChunker("langchain")

embedder = CodeEmbedder()

for document in documents:

    if document.language != "Python":
        continue

    chunks = chunker.chunk(
        document.content,
        document.path,
    )

    if chunks:

        text = EmbeddingFormatter.format(chunks[0])

        vector = embedder.embed_text(text)

        print(text)

        print()

        print("=" * 80)

        print()

        print(f"Vector Dimension: {len(vector)}")

        print()

        print(vector[:20])

        break