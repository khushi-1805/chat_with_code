from backend.code_parser import CodeParser
from backend.chunker.python_chunker import PythonChunker

parser = CodeParser()

documents = parser.parse_repository("repos/langchain")

chunker = PythonChunker()

for document in documents:

    if document.language != "Python":
        continue

    chunks = chunker.chunk(
        source_code=document.content,
        file_path=document.path,
        repository="langchain",
    )

    if chunks:

        print("=" * 80)

        print(chunks[0])

        print()

        print(chunks[0].content)

        break