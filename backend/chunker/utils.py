import ast
from typing import List, Optional

from backend.chunker.models import CodeChunk


# ============================================================
# IMPORTS
# ============================================================

def extract_imports(tree: ast.AST) -> List[str]:
    """
    Extract all imports from a Python file.
    """

    imports = []

    for node in ast.iter_child_nodes(tree):

        if isinstance(node, ast.Import):

            for alias in node.names:
                imports.append(alias.name)

        elif isinstance(node, ast.ImportFrom):

            module = node.module or ""

            for alias in node.names:
                imports.append(f"{module}.{alias.name}")

    return imports


# ============================================================
# DECORATORS
# ============================================================

def extract_decorators(node: ast.AST) -> List[str]:
    """
    Extract decorators from a class/function.
    """

    decorators = []

    if not hasattr(node, "decorator_list"):
        return decorators

    for decorator in node.decorator_list:

        try:
            decorators.append(ast.unparse(decorator))
        except Exception:
            pass

    return decorators


# ============================================================
# DOCSTRING
# ============================================================

def extract_docstring(node: ast.AST) -> Optional[str]:
    """
    Extract node docstring.
    """

    return ast.get_docstring(node)


# ============================================================
# CHUNK ID
# ============================================================

def generate_chunk_id(
    repository: str,
    path: str,
    chunk_type: str,
    symbol_name: str,
    parent_symbol: Optional[str] = None,
) -> str:

    if parent_symbol:

        return (
            f"{repository}:"
            f"{path}:"
            f"{parent_symbol}."
            f"{symbol_name}"
        )

    return (
        f"{repository}:"
        f"{path}:"
        f"{symbol_name}"
    )


# ============================================================
# EMBEDDING TEXT
# ============================================================

def build_embedding_text(chunk: CodeChunk) -> str:
    """
    Build richer text for embeddings.
    """

    lines = []

    lines.append(f"Repository: {chunk.repository}")
    lines.append(f"File: {chunk.path}")
    lines.append(f"Language: {chunk.language}")
    lines.append(f"Type: {chunk.chunk_type.value}")
    lines.append(f"Symbol: {chunk.symbol_name}")

    if chunk.parent_symbol:
        lines.append(f"Parent: {chunk.parent_symbol}")

    lines.append(
        f"Lines: {chunk.start_line}-{chunk.end_line}"
    )

    if chunk.metadata.get("imports"):

        lines.append(
            "Imports: "
            + ", ".join(chunk.metadata["imports"])
        )

    if chunk.metadata.get("decorators"):

        lines.append(
            "Decorators: "
            + ", ".join(chunk.metadata["decorators"])
        )

    if chunk.metadata.get("docstring"):

        lines.append(
            "Docstring: "
            + chunk.metadata["docstring"]
        )

    lines.append("")
    lines.append("Code:")
    lines.append(chunk.content)

    return "\n".join(lines)