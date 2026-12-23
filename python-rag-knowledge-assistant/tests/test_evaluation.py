from knowledge_assistant.evaluation import precision_at_k, recall_at_k, reciprocal_rank


def test_retrieval_metrics():
    retrieved = ["wrong", "target", "other"]
    relevant = {"target"}
    assert precision_at_k(retrieved, relevant, 3) == 1 / 3
    assert recall_at_k(retrieved, relevant, 3) == 1.0
    assert reciprocal_rank(retrieved, relevant) == 0.5


def test_recall_is_zero_when_no_relevant_document_is_retrieved():
    assert recall_at_k(["a", "b"], {"c"}, 2) == 0.0
