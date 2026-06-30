from dataclasses import dataclass
from backend.code_parser import CodeDocument

@dataclass
class CodeChunk:
    chunk_id: int
    path: str
    language: str
    content: str

class CodeChunker:

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    def chunk_document(self, document: CodeDocument):

      chunks = []

      text = document.content

      start = 0
      chunk_id = 0

      while start < len(text):

          end = min(start + self.chunk_size, len(text))

          chunk_text = text[start:end]

          chunks.append(
              CodeChunk(
                  chunk_id=chunk_id,
                  path=document.path,
                  language=document.language,
                  content=chunk_text,
              )
          )

          chunk_id += 1

          start += self.chunk_size - self.chunk_overlap

      return chunks
    def chunk_documents(self, documents):

      all_chunks = []

      for document in documents:

          chunks = self.chunk_document(document)

          all_chunks.extend(chunks)

      return all_chunks