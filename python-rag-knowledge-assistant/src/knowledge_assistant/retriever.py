import math
import re
from collections import Counter
from dataclasses import dataclass


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


@dataclass(frozen=True)
class SearchResult:
    chunk: dict
    score: float


class BM25Retriever:
    """Small, transparent BM25 implementation for a local document collection."""

    def __init__(self, documents: list[dict], k1: float = 1.5, b: float = 0.75):
        self.documents = documents
        self.k1 = k1
        self.b = b
        self.tokens = [tokenize(doc["text"]) for doc in documents]
        self.lengths = [len(tokens) for tokens in self.tokens]
        self.avg_length = sum(self.lengths) / len(self.lengths) if self.lengths else 0.0
        self.term_frequencies = [Counter(tokens) for tokens in self.tokens]
        self.document_frequency: Counter = Counter()
        for tokens in self.tokens:
            self.document_frequency.update(set(tokens))

    def search(self, query: str, top_k: int = 4) -> list[SearchResult]:
        terms = tokenize(query)
        if not terms or not self.documents:
            return []
        count = len(self.documents)
        scored = []
        for index, doc in enumerate(self.documents):
            score = 0.0
            frequencies = self.term_frequencies[index]
            length = self.lengths[index]
            for term in terms:
                frequency = frequencies.get(term, 0)
                if not frequency:
                    continue
                df = self.document_frequency[term]
                inverse_frequency = math.log(1 + (count - df + 0.5) / (df + 0.5))
                denominator = frequency + self.k1 * (
                    1 - self.b + self.b * length / max(self.avg_length, 1)
                )
                score += inverse_frequency * (
                    frequency * (self.k1 + 1) / denominator
                )
            if score > 0:
                scored.append(SearchResult(doc, score))
        return sorted(scored, key=lambda item: item.score, reverse=True)[:top_k]
