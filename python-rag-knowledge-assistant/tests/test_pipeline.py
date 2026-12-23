import asyncio
from knowledge_assistant.config import Settings
from knowledge_assistant.pipeline import KnowledgePipeline
from knowledge_assistant.store import SQLiteStore


def test_pipeline_ingests_and_abstains_without_evidence(tmp_path):
    database = str(tmp_path / "test.db")
    store = SQLiteStore(database)
    pipeline = KnowledgePipeline(store, Settings(database_path=database))
    result = pipeline.ingest(
        "Returns",
        "returns.md",
        "Customers can return items within 30 days. " * 4,
    )
    assert result["chunks_created"] >= 1
    response = asyncio.run(pipeline.ask("What is the lunar launch schedule?"))
    assert response["abstained"] is True
    assert response["citations"] == []
