"""Turn chunks into human-readable citations."""

from __future__ import annotations

from .chunk import Chunk


def cite_chunk(chunk: Chunk, short: bool = False) -> str:
    """Format a citation like 'chapter_3_draft.md (paragraph 2)'."""
    if short:
        return f"{chunk.source} (#{chunk.paragraph})"
    return f"{chunk.source} (paragraph {chunk.paragraph})"


def cite_chunks(chunks: list[Chunk]) -> list[str]:
    """Format citations for a list of chunks, deduplicated by source."""
    seen: set[str] = set()
    citations: list[str] = []
    for chunk in chunks:
        key = chunk.source
        if key in seen:
            continue
        seen.add(key)
        citations.append(cite_chunk(chunk))
    return citations
