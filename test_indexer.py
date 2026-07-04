from backend.code_parser import CodeParser
from backend.chunker.python_chunker import PythonChunker
from backend.embeddings.indexer import CodeIndexer

parser = CodeParser()

documents = parser.parse_repository("repos/langchain")

chunker = PythonChunker("langchain")

all_chunks = []

for document in documents:

    if document.language != "Python":
        continue

    all_chunks.extend(
        chunker.chunk(
            document.content,
            document.path,
        )
    )

print(f"Chunks: {len(all_chunks)}")

indexer = CodeIndexer()

embeddings, chunks = indexer.index(all_chunks[:10])

print()

print(f"Embeddings Shape: {embeddings.shape}")

print()

print(chunks[0].qualified_name)