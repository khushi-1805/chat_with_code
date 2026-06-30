from backend.code_parser import CodeParser
from backend.chunker.python_chunker import PythonChunker

parser = CodeParser()

documents = parser.parse_repository("repos/langchain")

chunker = PythonChunker(repository="langchain")

total_chunks = 0

for document in documents:

    if document.language != "Python":
        continue

    chunks = chunker.chunk(
        source_code=document.content,
        file_path=document.path,
    )

    total_chunks += len(chunks)
for chunk in chunks[:5]:
    print("=" * 80)
    print(chunk)
    print()

    print("Qualified Name:", chunk.qualified_name)
    print("Imports:", chunk.imports)
    print("Decorators:", chunk.decorators)
    print("Docstring:", chunk.docstring)
    print()

    print(chunk.content)
    print()