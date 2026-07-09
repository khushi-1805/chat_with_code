from backend.code_parser import CodeParser
from backend.chunker.python_chunker import PythonChunker
from backend.embeddings.indexer import CodeIndexer
from backend.embeddings.vector_store import VectorStore

parser = CodeParser()

documents = parser.parse_repository("repos/langchain")

chunker = PythonChunker("langchain")

chunks = []

for document in documents:

    if document.language != "Python":
        continue

    chunks.extend(
        chunker.chunk(
            document.content,
            document.path,
        )
    )

print("Total Chunks:", len(chunks))

indexer = CodeIndexer()

embeddings, chunks = indexer.index(chunks)

vector_store = VectorStore(
    embedding_dimension=indexer.embedder.embedding_dimension
)

vector_store.add(
    embeddings,
    chunks,
)

print("Saving...")

vector_store.save("vector_db/langchain")

print("Done!")