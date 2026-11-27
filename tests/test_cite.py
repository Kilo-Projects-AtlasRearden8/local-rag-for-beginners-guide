"""Offline tests for local_rag.cite."""

from local_rag.chunk import Chunk
from local_rag.cite import cite_chunk, cite_chunks


def test_cite_chunk_format():
    chunk = Chunk(source="chapter_3.md", paragraph=2, text="x", word_count=1)
    assert cite_chunk(chunk) == "chapter_3.md (paragraph 2)"


def test_cite_chunk_short():
    chunk = Chunk(source="chapter_3.md", paragraph=2, text="x", word_count=1)
    assert cite_chunk(chunk, short=True) == "chapter_3.md (#2)"


def test_cite_chunks_deduplicates_by_source():
    chunks = [
        Chunk(source="a.txt", paragraph=1, text="x", word_count=1),
        Chunk(source="a.txt", paragraph=3, text="y", word_count=1),
        Chunk(source="b.txt", paragraph=1, text="z", word_count=1),
    ]
    assert cite_chunks(chunks) == ["a.txt (paragraph 1)", "b.txt (paragraph 1)"]
