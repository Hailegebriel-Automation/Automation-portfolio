from dataclasses import dataclass
from .retriever import BM25Retriever


@dataclass(frozen=True)
class LabeledQuery:
    question: str
    relevant_document_ids: set[str]


def precision_at_k(retrieved: list[str], relevant: set[str], k: int) -> float:
    if k <= 0:
        raise ValueError("k must be positive")
    return sum(item in relevant for item in retrieved[:k]) / k


def recall_at_k(retrieved: list[str], relevant: set[str], k: int) -> float:
    if not relevant:
        return 0.0
    return len(set(retrieved[:k]) & relevant) / len(relevant)


def reciprocal_rank(retrieved: list[str], relevant: set[str]) -> float:
    for rank, item in enumerate(retrieved, start=1):
        if item in relevant:
            return 1.0 / rank
    return 0.0


def evaluate_retrieval(documents: list[dict], dataset: list[dict], k: int = 3) -> dict:
    retriever = BM25Retriever(documents)
    precision, recall, reciprocal = [], [], []
    for sample in dataset:
        results = retriever.search(sample["question"], top_k=k)
        ids = [result.chunk["document_id"] for result in results]
        relevant = set(sample["relevant_document_ids"])
        precision.append(precision_at_k(ids, relevant, k))
        recall.append(recall_at_k(ids, relevant, k))
        reciprocal.append(reciprocal_rank(ids, relevant))
    size = max(len(dataset), 1)
    return {
        "queries_evaluated": len(dataset),
        f"precision@{k}": round(sum(precision) / size, 4),
        f"recall@{k}": round(sum(recall) / size, 4),
        "mrr": round(sum(reciprocal) / size, 4),
    }
