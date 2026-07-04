from dataclasses import dataclass
from pathlib import Path


SUPPORTED_EXTENSIONS = {
    ".py",
    ".js",
    ".ts",
    ".tsx",
    ".java",
    ".cpp",
    ".c",
    ".cs",
    ".go",
    ".rs",
    ".php",
    ".html",
    ".css",
    ".json",
    ".yaml",
    ".yml",
    ".md",
}


IGNORE_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "dist",
    "build",
    ".idea",
    ".vscode",
}

LANGUAGE_MAP = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript React",
    ".java": "Java",
    ".cpp": "C++",
    ".c": "C",
    ".cs": "C#",
    ".go": "Go",
    ".rs": "Rust",
    ".php": "PHP",
    ".html": "HTML",
    ".css": "CSS",
    ".json": "JSON",
    ".yaml": "YAML",
    ".yml": "YAML",
    ".md": "Markdown",
}
@dataclass
class CodeDocument:
    path: str
    extension: str
    content: str
    language: str
class CodeParser:
    def __init__(self):
        self.documents = []
    def _read_file(self, file_path: Path) -> str:
      """
      Read the contents of a file.

      Returns an empty string if the file cannot be read.
      """

      try:
          with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
              return file.read()

      except Exception:
          return ""
    def parse_repository(self, repo_path: str):
      repo = Path(repo_path)

      self.documents = []

      for file in repo.rglob("*"):

          if not file.is_file():
              continue

          if any(part in IGNORE_DIRS for part in file.parts):
              continue

          if file.suffix.lower() not in SUPPORTED_EXTENSIONS:
              continue

          content = self._read_file(file)

          if not content.strip():
              continue

          document = CodeDocument(
              path=str(file.relative_to(repo)),
              extension=file.suffix,
              language=LANGUAGE_MAP.get(file.suffix, "Unknown"),
              content=content,
          )

          self.documents.append(document)

      return self.documents
    def parse_repository(self, repo_path: str):
      repo = Path(repo_path)

      self.documents = []

      for file in repo.rglob("*"):

          if not file.is_file():
              continue

          if any(part in IGNORE_DIRS for part in file.parts):
              continue

          if file.suffix.lower() not in SUPPORTED_EXTENSIONS:
              continue

          content = self._read_file(file)

          if not content.strip():
              continue

          document = CodeDocument(
              path=str(file.relative_to(repo)),
              extension=file.suffix,
               language=LANGUAGE_MAP.get(file.suffix, "Unknown"),
              content=content,
          )

          self.documents.append(document)

      return self.documents
      
