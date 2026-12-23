import sqlite3
from pathlib import Path
from .chunking import Chunk


class SQLiteStore:
    def __init__(self, database_path: str):
        self.database_path = database_path
        Path(database_path).parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self):
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self):
        with self._connect() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS chunks (
                    chunk_id TEXT PRIMARY KEY,
                    document_id TEXT NOT NULL,
                    title TEXT NOT NULL,
                    source TEXT NOT NULL,
                    text TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)
            db.execute("CREATE INDEX IF NOT EXISTS idx_chunks_document ON chunks(document_id)")

    def replace_document(self, document_id: str, chunks: list[Chunk]) -> None:
        with self._connect() as db:
            db.execute("DELETE FROM chunks WHERE document_id = ?", (document_id,))
            db.executemany(
                """INSERT INTO chunks(chunk_id, document_id, title, source, text)
                   VALUES (?, ?, ?, ?, ?)""",
                [(c.chunk_id, c.document_id, c.title, c.source, c.text) for c in chunks],
            )

    def list_chunks(self) -> list[dict]:
        with self._connect() as db:
            rows = db.execute(
                "SELECT chunk_id, document_id, title, source, text FROM chunks ORDER BY created_at"
            ).fetchall()
        return [dict(row) for row in rows]

    def count(self) -> int:
        with self._connect() as db:
            return int(db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0])
