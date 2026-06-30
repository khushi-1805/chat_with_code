from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class ChunkType(str, Enum):
    MODULE = "module"
    CLASS = "class"
    FUNCTION = "function"
    METHOD = "method"


@dataclass(slots=True)
class CodeChunk:

    id: str

    repository: str

    path: str

    language: str

    chunk_type: ChunkType

    symbol_name: str

    qualified_name: str

    parent_symbol: Optional[str]

    start_line: int

    end_line: int

    content: str

    imports: list[str] = field(default_factory=list)

    decorators: list[str] = field(default_factory=list)

    docstring: Optional[str] = None

    metadata: dict = field(default_factory=dict)
    @property
    def line_count(self):
      return self.end_line - self.start_line + 1

    def __repr__(self):
        return (
            f"CodeChunk("
            f"type={self.chunk_type.value}, "
            f"symbol={self.symbol_name}, "
            f"file={self.path}, "
            f"lines={self.start_line}-{self.end_line}"
            f")"
        )