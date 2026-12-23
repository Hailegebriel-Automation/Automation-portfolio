# Evidence-First RAG Knowledge Assistant

A Python document-question-answering service built to demonstrate the engineering behind a reliable Retrieval-Augmented Generation (RAG) workflow—not just a chatbot wrapper.

It ingests Markdown/text knowledge sources, chunks and stores them in SQLite, retrieves evidence with a transparent BM25 ranker, and answers with source citations. When no relevant evidence is found, it abstains instead of guessing. An optional OpenAI-compatible chat-completions endpoint can synthesize answers; the project also runs offline with an extractive fallback.

## Why this project

Business teams often need answers from internal policies, operating procedures, and technical documentation. A useful assistant must do more than produce fluent text: it should retrieve the right evidence, show where the answer came from, and recognize when the knowledge base cannot answer.

## Architecture

```text
Markdown / text files
        |
        v
  Chunking + stable IDs
        |
        v
     SQLite store
        |
        v
 BM25 retrieval (top-k)
        |
        +---- no evidence ----> explicit abstention
        |
        v
  bounded source context
        |
        v
 optional LLM synthesis / offline extractive mode
        |
        v
 answer + source citations
```

## Engineering features

- **Document ingestion:** text validation, deterministic document IDs, chunk IDs, configurable chunk size and overlap.
- **Retrieval:** a readable BM25 implementation with term-frequency and inverse-document-frequency weighting.
- **Grounded responses:** source excerpts and stable citation IDs accompany answers.
- **Abstention:** low-evidence queries return an explicit "I don't know" response.
- **Provider boundary:** optional OpenAI-compatible chat-completions API; offline mode requires no API key.
- **Persistence:** SQLite storage with parameterized SQL and document re-ingestion support.
- **API:** FastAPI endpoints with Pydantic request/response validation and interactive Swagger docs.
- **Evaluation:** labelled golden queries and deterministic Precision@K, Recall@K, and MRR metrics.
- **Testing:** unit tests for chunking, retrieval, metrics, and the evidence/no-evidence path.

## Technology

Python 3.10+, FastAPI, Pydantic v2, SQLite, BM25, HTTPX, pytest.

## Quick start

```bash
git clone https://github.com/Hailegebriel-Automation/Automation-portfolio.git
cd Automation-portfolio/python-rag-knowledge-assistant

python -m venv .venv
# Windows: .venv\\Scripts\\activate
source .venv/bin/activate

python -m pip install -e ".[dev]"
```

### Start the API

```bash
uvicorn knowledge_assistant.api:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API.

### Add a document

```bash
curl -X POST http://127.0.0.1:8000/documents \\
  -H "Content-Type: application/json" \\
  -d '{"title":"Returns policy","source":"returns-policy.md","text":"Customers can request a return within 30 days after delivery. Refunds are issued after inspection."}'
```

### Ask a question

```bash
curl -X POST http://127.0.0.1:8000/ask \\
  -H "Content-Type: application/json" \\
  -d '{"question":"How long do customers have to request a return?","top_k":3}'
```

The response includes the answer, whether the system abstained, its generation mode, retrieval score, and citations. Without LLM credentials, the assistant uses an extractive offline response.

### Use the CLI

```bash
evidence-rag ingest data/sample_docs/returns-policy.md
evidence-rag ask "How long do customers have to request a return?"
```

### Configure an optional LLM

Copy `.env.example` to `.env`, set `LLM_BASE_URL`, `LLM_API_KEY`, and `LLM_MODEL`, then load those environment variables in your shell before starting the API. The endpoint must implement the OpenAI-compatible `/chat/completions` contract. Never commit API keys.

## Run tests

```bash
pytest -q
```

## Evaluation approach

Run the deterministic retrieval benchmark from the project directory:

```bash
python scripts/evaluate.py
```

The included golden query set is labelled with expected document IDs. Retrieval is evaluated separately from answer generation using:

- **Precision@K:** fraction of retrieved results that are relevant.
- **Recall@K:** fraction of relevant documents found in the top K.
- **MRR:** rewards placing the first relevant document near the top.

The benchmark is intentionally deterministic and offline. It is a small demonstration dataset, not a claim of production accuracy. Add representative questions from a real knowledge base before drawing conclusions.

## API reference

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service and indexed chunk count |
| POST | `/documents` | Ingest or replace a source document |
| POST | `/ask` | Retrieve evidence and answer a question |

## Limitations and next steps

- BM25 is lexical retrieval; it does not understand semantic similarity as an embedding model would.
- The sample corpus and golden dataset are small and illustrative.
- The offline generator extracts a relevant passage; it is not an LLM.
- Authentication, multi-user document permissions, PDF parsing, background ingestion, and deployment are not included.
- The optional LLM mode has not been configured with a live provider in this repository.

Potential next experiments: compare BM25 with dense retrieval, add hybrid fusion and reranking, expand the labelled evaluation set, add request tracing and latency measurements, and introduce authentication/document-level access control.

## Project status

Portfolio engineering project. The repository documents implemented functionality and known limitations; no live customer deployment or production benchmark is claimed.
