if __name__ == '__main__':
    from backend.embeddings.embedder import CodeEmbedder
    from backend.code_parser import CodeParser
    from backend.chunker.python_chunker import PythonChunker
    from backend.embeddings.indexer import CodeIndexer
    from backend.embeddings.vector_store import VectorStore
    from backend.retriever import CodeRetriever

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

    indexer = CodeIndexer()

    embeddings, chunks = indexer.index(chunks)

    vector_store = VectorStore(
        embedding_dimension=indexer.embedder.embedding_dimension
    )

    vector_store.add(
        embeddings,
        chunks,
    )

    retriever = CodeRetriever(vector_store)

    results = retriever.retrieve(
        "How does CharacterTextSplitter split text?"
    )
    print("len",len(vector_store.chunks))
    for result in results:
        
        print("=" * 80)
        print(result["score"])
        print(result["chunk"].qualified_name)
        print(result["chunk"].path)
