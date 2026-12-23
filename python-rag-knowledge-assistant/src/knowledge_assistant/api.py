from fastapi import FastAPI, HTTPException
from .config import settings
from .pipeline import KnowledgePipeline
from .schemas import AskRequest, AskResponse, IngestRequest
from .store import SQLiteStore

store = SQLiteStore(settings.database_path)
pipeline = KnowledgePipeline(store, settings)
app = FastAPI(
    title="Evidence-First Knowledge Assistant",
    description="Document Q&A API with source citations, abstention, and retrieval evaluation.",
    version="1.0.0",
)


@app.get("/health")
def health():
    return {"status": "ok", "indexed_chunks": store.count()}


@app.post("/documents")
def ingest_document(request: IngestRequest):
    try:
        return pipeline.ingest(request.title, request.source, request.text)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/ask", response_model=AskResponse)
async def ask_question(request: AskRequest):
    try:
        return await pipeline.ask(request.question, request.top_k)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Answer generation failed: {exc}") from exc
