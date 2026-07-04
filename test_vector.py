from backend.code_parser import CodeParser
from backend.chunker.python_chunker import PythonChunker
from backend.embeddings.indexer import CodeIndexer
from backend.embeddings.vector_store import VectorStore

# --------------------------------------------------
# Parse Repository
# --------------------------------------------------

parser = CodeParser()

documents = parser.parse_repository("repos/langchain")

# --------------------------------------------------
# Chunk Repository
# --------------------------------------------------

chunker = PythonChunker(repository="langchain")

all_chunks = []

for document in documents:

    if document.language != "Python":
        continue

    chunks = chunker.chunk(
        document.content,
        document.path,
    )

    all_chunks.extend(chunks)

print(f"Total Chunks: {len(all_chunks)}")

# --------------------------------------------------
# Generate Embeddings
# --------------------------------------------------

indexer = CodeIndexer()

# Test with first 10 chunks for now
embeddings, chunks = indexer.index(all_chunks[:10])

print(f"\nEmbedding Shape: {embeddings.shape}")

# --------------------------------------------------
# Create Vector Store
# --------------------------------------------------

store = VectorStore(
    embedding_dimension=embeddings.shape[1]
)

store.add(
    embeddings,
    chunks,
)

print(f"\nVectors Stored: {store.index.ntotal}")

# --------------------------------------------------
# Save Vector Store
# --------------------------------------------------

store.save("vector_db/langchain")

print("\nVector Store Saved Successfully!")

store = VectorStore(384)

store.load("vector_db/langchain")