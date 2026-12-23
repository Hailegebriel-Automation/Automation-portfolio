import json
from pathlib import Path
from knowledge_assistant.chunking import split_into_chunks
from knowledge_assistant.evaluation import evaluate_retrieval

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "data" / "sample_docs"
LABELS = {
    "returns-policy.md": "RETURNS_DOC",
    "shipping-policy.md": "SHIPPING_DOC",
    "account-support.md": "ACCOUNT_DOC",
}


def main():
    documents = []
    for path in sorted(DOCS.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        chunks = split_into_chunks(text, path.stem, path.stem, path.name)
        documents.extend(
            {"document_id": LABELS[path.name], "text": chunk.text}
            for chunk in chunks
        )
    dataset = json.loads(
        (ROOT / "data" / "evaluation" / "golden_queries.json").read_text(encoding="utf-8")
    )
    print(json.dumps(evaluate_retrieval(documents, dataset, k=3), indent=2))


if __name__ == "__main__":
    main()
