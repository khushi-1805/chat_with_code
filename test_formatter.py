from backend.code_parser import CodeParser
from backend.chunker.python_chunker import PythonChunker
from backend.embeddings.formatter import EmbeddingFormatter

parser = CodeParser()

documents = parser.parse_repository("repos/langchain")

chunker = PythonChunker(repository="langchain")

for document in documents:

    if document.language != "Python":
        continue

    chunks = chunker.chunk(
        document.content,
        document.path,
    )

    if chunks:

        formatted = EmbeddingFormatter.format(chunks[0])

        print(formatted)

        break