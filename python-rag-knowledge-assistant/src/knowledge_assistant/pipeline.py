from hashlib import sha256
from .chunking import split_into_chunks
from .config import Settings
from .generator import generate_answer
from .retriever import BM25Retriever
from .store import SQLiteStore


class KnowledgePipeline:
    def __init__(self, store: SQLiteStore, settings: Settings):
        self.store = store
        self.settings = settings

    def ingest(self, title: str, source: str, text: str) -> dict:
        document_id = sha256(source.encode()).hexdigest()[:16]
        chunks = split_into_chunks(text, document_id, title, source)
        if not chunks:
            raise ValueError("Document contains no indexable text.")
        self.store.replace_document(document_id, chunks)
        return {"document_id": document_id, "chunks_created": len(chunks)}

    def retrieve(self, question: str, top_k: int = 4):
        return BM25Retriever(self.store.list_chunks()).search(question, top_k)

    async def ask(self, question: str, top_k: int = 4) -> dict:
        results = self.retrieve(question, top_k)
        top_score = results[0].score if results else 0.0
        if not results or top_score < self.settings.min_relevance_score:
            return {
                "answer": "I don't know based on the indexed documents. Please add a relevant source.",
                "abstained": True,
                "mode": "no-evidence",
                "citations": [],
                "retrieval_score": top_score,
            }

        answer, mode = await generate_answer(question, results, self.settings)
        citations = [
            {
                "chunk_id": item.chunk["chunk_id"],
                "title": item.chunk["title"],
                "source": item.chunk["source"],
                "excerpt": item.chunk["text"][:300],
            }
            for item in results
        ]
        return {
            "answer": answer,
            "abstained": False,
            "mode": mode,
            "citations": citations,
            "retrieval_score": top_score,
        }
