from knowledge_assistant.retriever import BM25Retriever


def test_bm25_ranks_relevant_document_first():
    docs = [
        {"document_id": "returns", "text": "Returns are accepted within thirty days."},
        {"document_id": "shipping", "text": "Standard shipping takes five business days."},
    ]
    results = BM25Retriever(docs).search("How many days for returns?", top_k=2)
    assert results[0].chunk["document_id"] == "returns"


def test_empty_index_returns_no_results():
    assert BM25Retriever([]).search("anything") == []
