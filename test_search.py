from backend.embeddings.embedder import CodeEmbedder
from backend.embeddings.vector_store import VectorStore

embedder = CodeEmbedder()

store = VectorStore(
    embedding_dimension=embedder.embedding_dimension
)

store.load("vector_db/langchain")

query = "Find all package directories"

query_vector = embedder.embed_text(query)

results = store.search(
    query_vector,
    k=3,
)

print("=" * 80)

for chunk in results:

    print()

    print(chunk.qualified_name)

    print(chunk.path)

    print("-" * 40)

    print(chunk.content[:300])