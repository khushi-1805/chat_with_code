from fastapi import FastAPI

app = FastAPI(
    title="GitHub RAG Assistant",
    description="A RAG-powered chatbot for GitHub repositories.",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to GitHub RAG Assistant!"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }