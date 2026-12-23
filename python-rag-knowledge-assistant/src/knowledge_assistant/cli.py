import argparse
import asyncio
from pathlib import Path
from .config import settings
from .pipeline import KnowledgePipeline
from .store import SQLiteStore


def main():
    parser = argparse.ArgumentParser(description="Manage the Evidence-First RAG assistant.")
    sub = parser.add_subparsers(dest="command", required=True)
    ingest = sub.add_parser("ingest", help="Index a .txt or .md file")
    ingest.add_argument("file", type=Path)
    ingest.add_argument("--title", default=None)
    ask = sub.add_parser("ask", help="Ask a question against indexed documents")
    ask.add_argument("question")
    ask.add_argument("--top-k", type=int, default=4)
    args = parser.parse_args()

    pipeline = KnowledgePipeline(SQLiteStore(settings.database_path), settings)
    if args.command == "ingest":
        if args.file.suffix.lower() not in {".txt", ".md"}:
            parser.error("Only .txt and .md files are supported.")
        result = pipeline.ingest(
            args.title or args.file.stem.replace("_", " ").title(),
            str(args.file),
            args.file.read_text(encoding="utf-8"),
        )
        print(result)
    else:
        print(asyncio.run(pipeline.ask(args.question, args.top_k)))


if __name__ == "__main__":
    main()
