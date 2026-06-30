from backend.chunker.models import CodeChunk, ChunkType
from backend.chunker.utils import build_embedding_text

chunk = CodeChunk(
    id="1",
    repository="langchain",
    path="auth.py",
    language="Python",
    chunk_type=ChunkType.METHOD,
    symbol_name="login",
    parent_symbol="UserService",
    start_line=10,
    end_line=20,
    content="def login():\n    pass",
    metadata={
        "imports": ["os", "typing.Optional"],
        "decorators": ["login_required"],
        "docstring": "Authenticate user"
    }
)

print(build_embedding_text(chunk))