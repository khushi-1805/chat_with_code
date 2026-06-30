import ast
from pathlib import Path
from typing import List

from backend.chunker.models import CodeChunk, ChunkType
from backend.chunker.utils import (
    extract_imports,
    extract_decorators,
    extract_docstring,
    generate_chunk_id,
)

class PythonChunker:
    """
    Semantic AST-based Python chunker.
    Extracts classes, methods and functions as independent chunks.
    """

    def __init__(
        self,
        repository: str,
        max_chunk_lines: int = 250,
    ):
        self.repository = repository
        self.max_chunk_lines = max_chunk_lines

        self.source_code = ""
        self.lines = []

        self.file_path = ""

        self.imports = []

        self.chunks: List[CodeChunk] = []

    ############################################################

    def chunk(
        self,
        source_code: str,
        file_path: str,
    ) -> List[CodeChunk]:
        """
        Parse a Python file and return semantic chunks.
        """

        self.source_code = source_code

        self.lines = source_code.splitlines()

        # Always use forward slashes
        self.file_path = Path(file_path).as_posix()

        self.chunks = []

        try:
            tree = ast.parse(source_code)
        except SyntaxError:
            return []

        # File-level imports
        self.imports = extract_imports(tree)

        # Begin recursive traversal
        self._visit_module(tree)

        return self.chunks
    ############################################################
# AST Traversal
############################################################

    def _visit_module(self, tree: ast.Module):
        """
        Visit every top-level node in the module.
        """

        for node in tree.body:

            if isinstance(node, ast.ClassDef):
                self._visit_class(node)

            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                self._visit_function(node)

            # Ignore imports because we've already extracted them.


    ############################################################

    def _visit_class(self, node: ast.ClassDef):
        """
        Visit a class and all its methods.
        """

        # Create a chunk for the class itself
        self._create_chunk(
            node=node,
            chunk_type=ChunkType.CLASS,
            symbol_name=node.name,
            parent_symbol=None,
        )

        # Visit methods inside the class
        for child in node.body:

            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):

                self._visit_function(
                    child,
                    parent_class=node.name,
                )


    ############################################################

    def _visit_function(
        self,
        node: ast.FunctionDef | ast.AsyncFunctionDef,
        parent_class: str | None = None,
    ):
        """
        Visit a standalone function or a class method.
        """

        chunk_type = (
            ChunkType.METHOD
            if parent_class
            else ChunkType.FUNCTION
        )

        self._create_chunk(
            node=node,
            chunk_type=chunk_type,
            symbol_name=node.name,
            parent_symbol=parent_class,
        )
    ############################################################
    # Chunk Creation
    ############################################################

    def _create_chunk(
        self,
        node,
        chunk_type: ChunkType,
        symbol_name: str,
        parent_symbol: str | None,
    ):
        """
        Create a semantic CodeChunk from an AST node.
        """

        start_line = node.lineno
        end_line = node.end_lineno

        if end_line is None:
            return

        source = self._extract_source(start_line, end_line)

        qualified_name = (
            f"{parent_symbol}.{symbol_name}"
            if parent_symbol
            else symbol_name
        )

        decorators = extract_decorators(node)

        docstring = extract_docstring(node)

        chunk = CodeChunk(

            id=generate_chunk_id(
                repository=self.repository,
                path=self.file_path,
                chunk_type=chunk_type.value,
                symbol_name=symbol_name,
                parent_symbol=parent_symbol,
            ),

            repository=self.repository,

            path=self.file_path,

            language="Python",

            chunk_type=chunk_type,

            symbol_name=symbol_name,

            qualified_name=qualified_name,

            parent_symbol=parent_symbol,

            start_line=start_line,

            end_line=end_line,

            content=source,

            imports=self.imports,

            decorators=decorators,

            docstring=docstring,

            metadata={
                "line_count": end_line - start_line + 1
            },
        )

        # Large symbols will be handled later
        if chunk.line_count > self.max_chunk_lines:

            self._split_large_chunk(chunk)

        else:

            self.chunks.append(chunk)


    ############################################################
    # Source Extraction
    ############################################################

    def _extract_source(
        self,
        start_line: int,
        end_line: int,
    ) -> str:
        """
        Extract original source code using line numbers.
        """

        return "\n".join(
            self.lines[start_line - 1:end_line]
        )
    ############################################################
    # Large Chunk Handler
    ############################################################

    def _split_large_chunk(
        self,
        chunk: CodeChunk,
    ):
        """
        Version 1:
        Keep large chunks intact but mark them.
        """

        chunk.metadata["oversized"] = True
        chunk.metadata["max_chunk_lines"] = self.max_chunk_lines

        self.chunks.append(chunk)


    ############################################################
    # Public Helper
    ############################################################

    def get_chunks(self) -> List[CodeChunk]:
        """
        Return all generated chunks.
        """

        return self.chunks