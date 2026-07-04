from backend.code_parser import CodeParser

parser = CodeParser()
from pathlib import Path

repo_path = Path("repos") / "langchain"
documents = parser.parse_repository(str(repo_path))
print(f"Documents Found: {len(documents)}")

print()

print(documents[0])
