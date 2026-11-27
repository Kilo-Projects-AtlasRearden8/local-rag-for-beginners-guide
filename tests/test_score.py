"""Offline tests for local_rag.score."""

import pytest

from local_rag.chunk import Chunk
from local_rag.score import score_chunks


def _chunk(source: str, text: str) -> Chunk:
    return Chunk(source=source, paragraph=1, text=text, word_count=len(text.split()))


def test_relevant_chunk_scores_higher():
    chunks = [
        _chunk("a.txt", "the cat sits on the mat"),
        _chunk("b.txt", "quantum physics and entanglement theory"),
    ]
    scored = score_chunks(chunks, "cat mat")
    assert scored[0][0].source == "a.txt"
    assert scored[0][1] > scored[1][1]


def test_stopwords_are_ignored():
    chunks = [_chunk("a.txt", "the cat"), _chunk("b.txt", "the dog")]
    scored = score_chunks(chunks, "the")
    assert all(score == 0.0 for _, score in scored)


def test_empty_question_scores_zero():
    chunks = [_chunk("a.txt", "anything at all")]
    scored = score_chunks(chunks, "")
    assert all(score == 0.0 for _, score in scored)


def test_result_sorted_best_first_with_deterministic_ties():
    chunks = [
        _chunk("b.txt", "alpha beta gamma"),
        _chunk("a.txt", "alpha beta gamma"),
    ]
    scored = score_chunks(chunks, "alpha beta gamma")
    assert scored[0][0].source == "a.txt"
    assert scored[1][0].source == "b.txt"


def test_no_chunks_returns_empty():
    assert score_chunks([], "anything") == []
