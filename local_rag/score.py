"""Score document chunks by how well they match a question."""

from __future__ import annotations

import re

from .chunk import Chunk


def _words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", text.lower())


def score_chunks(chunks: list[Chunk], question: str) -> list[tuple[Chunk, float]]:
    """Return chunks scored by keyword overlap with the question, best first.

    Score = number of distinct question words that appear in the chunk.
    Ties break by earlier appearance in the folder.
    """
    query_words = set(_words(question)) - {
        "the", "a", "an", "and", "or", "is", "are", "was", "were",
        "in", "on", "at", "to", "for", "of", "with", "by", "from",
        "which", "what", "who", "where", "when", "how", "do", "does",
    }
    if not query_words:
        return [(chunk, 0.0) for chunk in chunks]

    scored: list[tuple[Chunk, float]] = []
    for index, chunk in enumerate(chunks):
        chunk_words = set(_words(chunk.text))
        matches = len(query_words & chunk_words)
        scored.append((chunk, float(matches)))

    scored.sort(key=lambda item: (-item[1], item[0].source, item[0].paragraph))
    return scored
