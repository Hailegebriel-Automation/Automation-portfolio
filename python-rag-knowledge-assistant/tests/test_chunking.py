from knowledge_assistant.chunking import split_into_chunks


def test_chunking_returns_stable_ids_and_preserves_text():
    text = "First sentence has useful content. " * 30
    chunks = split_into_chunks(text, "doc1", "Title", "source", max_chars=250, overlap_chars=30)
    assert len(chunks) > 1
    assert chunks == split_into_chunks(text, "doc1", "Title", "source", max_chars=250, overlap_chars=30)
    assert all(chunk.text for chunk in chunks)


def test_empty_text_returns_no_chunks():
    assert split_into_chunks("   ", "doc1", "Title", "source") == []
