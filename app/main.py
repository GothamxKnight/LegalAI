
from fastapi import FastAPI  # pyright: ignore[reportMissingImports]  # type: ignore

app = FastAPI(
    title="Self-Verified Legal RAG",
    version="0.1.0"
)

@app.get("/")
def home():
    return {"message": "Legal RAG Agent is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}
