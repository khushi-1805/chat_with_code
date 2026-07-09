from backend.embeddings.vector_store import VectorStore
from backend.embeddings.embedder import CodeEmbedder
from backend.retriever import CodeRetriever
from backend.rag import CodeRAG
from backend.prompts import PromptBuilder
# ----------------------------------------
# Load existing vector store
# ----------------------------------------

embedder = CodeEmbedder()

vector_store = VectorStore(
    embedding_dimension=embedder.embedding_dimension
)

repository = "langchain"

vector_store.load(
    f"vector_db/{repository}"
)

# ----------------------------------------
# Create Retriever
# ----------------------------------------
retriever = CodeRetriever(
    vector_store
)
# ----------------------------------------
# Create RAG
# ----------------------------------------

rag = CodeRAG(retriever)

# ----------------------------------------
# Ask Question
# ----------------------------------------

question = "How does CharacterTextSplitter split text?"

answer = rag.ask(question)
print("len ",len(vector_store.chunks))
print("\nQuestion:")
print(question)

print("\nAnswer:")
print(answer)