# Software Development Projects

Practical projects demonstrating backend engineering, AI application architecture, Python, JavaScript, React, and Next.js. Each repository includes setup instructions, implementation details, and documented limitations.

## Projects

### 1. Python — Evidence-First RAG Knowledge Assistant
A document Q&A service that ingests Markdown/text, chunks and stores evidence in SQLite, retrieves passages with BM25, returns source citations, and abstains when the knowledge base does not contain relevant evidence. Includes a FastAPI interface, optional OpenAI-compatible generation, an offline fallback, a labelled retrieval benchmark, and automated tests.

**Technology:** Python 3.10+, FastAPI, Pydantic, SQLite, BM25, HTTPX, pytest  
[Open project](./python-rag-knowledge-assistant/README.md)

### 2. Python — Lead Data Quality Tool
A command-line CSV processing utility that normalizes lead records, validates required fields and budgets, detects duplicate emails, and separates accepted and rejected records.

**Technology:** Python, CSV, argparse, pathlib, unittest  
[Open project](./python-lead-data-quality/README.md)

### 3. JavaScript — API Status Checker
A Node.js command-line tool that checks configured HTTP endpoints, measures response time, handles timeout and network failures, and exports a JSON report.

**Technology:** JavaScript (ES modules), Node.js 18+, Fetch API, node:test  
[Open project](./javascript-api-status-checker/README.md)

### 4. React / Next.js — Lead Desk
A responsive lead management dashboard with summary metrics, search, status filters, lead creation, duplicate-email checks, status updates, and browser persistence.

**Technology:** Next.js App Router, React, TypeScript, CSS  
[Open project](./nextjs-lead-desk/README.md)

## Engineering approach

- Keep each project focused on a clear use case and explicit requirements.
- Validate input and handle expected failures.
- Test core behavior and measure retrieval quality where applicable.
- Document setup, architecture, trade-offs, and known limitations.
- Distinguish implemented features from optional integrations and future work.
