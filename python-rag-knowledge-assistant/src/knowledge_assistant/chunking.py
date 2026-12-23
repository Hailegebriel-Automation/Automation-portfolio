import re
from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    document_id: str
    title: str
    source: str
    text: str


def split_into_chunks(
    text: str,
    document_id: str,
    title: str,
    source: str,
    max_chars: int = 900,
    overlap_chars: int = 120,
) -> list[Chunk]:
    """Split text near paragraph/sentence boundaries while preserving a small overlap."""
    if max_chars < 200 or overlap_chars < 0 or overlap_chars >= max_chars:
        raise ValueError("Require max_chars >= 200 and 0 <= overlap_chars < max_chars.")

    normalized = re.sub(r"\s+", " ", text).strip()
    if not normalized:
        return []

    sentences = re.split(r"(?<=[.!?])\s+", normalized)
    windows: list[str] = []
    current = ""

    for sentence in sentences:
        if len(sentence) > max_chars:
            if current:
                windows.append(current)
                current = ""
            start = 0
            while start < len(sentence):
                end = min(start + max_chars, len(sentence))
                windows.append(sentence[start:end].strip())
                if end == len(sentence):
                    break
                start = end - overlap_chars
            continue

        candidate = f"{current} {sentence}".strip()
        if current and len(candidate) > max_chars:
            windows.append(current)
            carry = current[-overlap_chars:] if overlap_chars else ""
            current = f"{carry} {sentence}".strip()
        else:
            current = candidate

    if current:
        windows.append(current)

    chunks: list[Chunk] = []
    for index, content in enumerate(windows):
        digest = sha256(f"{document_id}:{index}:{content}".encode()).hexdigest()[:12]
        chunks.append(
            Chunk(
                chunk_id=f"{document_id}-{digest}",
                document_id=document_id,
                title=title,
                source=source,
                text=content,
            )
        )
    return chunks
