from backend.code_parser import CodeParser
from backend.chunker import CodeChunker

parser = CodeParser()

documents = parser.parse_repository("repos/langchain")

chunker = CodeChunker()

chunks = chunker.chunk_documents(documents)

print(f"Documents: {len(documents)}")
print(f"Chunks: {len(chunks)}")

print()

print(chunks[0])