"""Offline tests for local_rag.query (network calls are faked)."""

import json
from unittest import mock

import pytest

from local_rag.chunk import Chunk
from local_rag.query import ask_ollama, build_context, build_prompt, main


def _chunks():
    return [
        Chunk(source="a.txt", paragraph=1, text="alpha beta gamma", word_count=3),
        Chunk(source="b.txt", paragraph=2, text="delta epsilon zeta", word_count=3),
    ]


def test_build_context_returns_top_chunks_with_citations():
    ctx = build_context(_chunks(), "alpha gamma", top_k=1)
    assert "a.txt (paragraph 1)" in ctx
    assert "alpha beta gamma" in ctx
    assert "b.txt" not in ctx


def test_build_context_empty_returns_empty():
    assert build_context([], "anything") == ""


def test_build_prompt_contains_context_and_question():
    prompt = build_prompt("some context", "what is alpha?")
    assert "some context" in prompt
    assert "what is alpha?" in prompt


def test_ask_ollama_returns_answer(monkeypatch):
    fake_response = {
        "message": {"content": "The answer is 42."},
    }

    class FakeResponse:
        def read(self):
            return json.dumps(fake_response).encode("utf-8")

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    with mock.patch("urllib.request.urlopen", return_value=FakeResponse()):
        answer = ask_ollama("question", _chunks(), model="llama3.2:3b")
    assert answer == "The answer is 42."


def test_ask_ollama_connection_error_is_a_message(monkeypatch):
    import urllib.error

    with mock.patch("urllib.request.urlopen",
                    side_effect=urllib.error.URLError("refused")):
        answer = ask_ollama("question", _chunks())
    assert "Could not reach Ollama" in answer


def test_ask_ollama_no_chunks_returns_message():
    answer = ask_ollama("question", [])
    assert "No relevant document chunks" in answer


def test_main_prints_answer_and_sources(capsys, monkeypatch, tmp_path):
    (tmp_path / "notes.txt").write_text("the cat sits on the mat", encoding="utf-8")

    class FakeResponse:
        def read(self):
            return json.dumps({"message": {"content": "The cat sits on the mat."}}).encode("utf-8")

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    with mock.patch("urllib.request.urlopen", return_value=FakeResponse()):
        code = main(["--folder", str(tmp_path), "--question", "where is the cat?"])

    captured = capsys.readouterr()
    assert "The cat sits on the mat" in captured.out
    assert "Sources:" in captured.out
    assert "notes.txt" in captured.out
    assert code == 0
