"""Offline tests for local_rag.chunk."""

import os
import pytest

from local_rag.chunk import (
    Chunk,
    chunk_document,
    chunk_text,
    load_folder,
    read_file,
    split_into_paragraphs,
)


def test_chunk_text_splits_long_text():
    text = " ".join(f"word{i}" for i in range(100))
    chunks = chunk_text(text, chunk_words=30, overlap_words=5)
    assert len(chunks) == 4
    assert all(len(chunk.split()) == 30 for chunk in chunks[:-1])
    assert len(chunks[-1].split()) == 25


def test_chunk_text_respects_overlap():
    text = " ".join(f"word{i}" for i in range(70))
    chunks = chunk_text(text, chunk_words=30, overlap_words=10)
    tail = chunks[0].split()[-10:]
    head = chunks[1].split()[:10]
    assert tail == head


def test_chunk_text_empty_returns_empty():
    assert chunk_text("") == []
    assert chunk_text("   \n   ") == []


def test_chunk_text_invalid_args_raise():
    with pytest.raises(ValueError):
        chunk_text("one two three", chunk_words=0)
    with pytest.raises(ValueError):
        chunk_text("one two three", chunk_words=5, overlap_words=5)


def test_split_into_paragraphs_skips_blanks():
    text = "para one\n\n\npara two\n   \npara three"
    assert split_into_paragraphs(text) == ["para one", "para two", "para three"]


def test_chunk_document_numbers_paragraphs():
    text = "first paragraph here\nsecond paragraph here"
    chunks = chunk_document("notes.md", text)
    assert len(chunks) == 2
    assert chunks[0].source == "notes.md"
    assert chunks[0].paragraph == 1
    assert chunks[1].paragraph == 2
    assert chunks[0].word_count == len(chunks[0].text.split())


def test_load_folder_reads_txt_and_md(tmp_path):
    (tmp_path / "b.txt").write_text("beta content", encoding="utf-8")
    (tmp_path / "a.md").write_text("alpha content", encoding="utf-8")
    (tmp_path / ".hidden.md").write_text("hidden", encoding="utf-8")
    (tmp_path / "ignore.csv").write_text("x,y", encoding="utf-8")

    chunks = load_folder(str(tmp_path))
    sources = [chunk.source for chunk in chunks]
    assert sources == ["a.md", "b.txt"]
    assert chunks[0].text == "alpha content"
    assert chunks[1].text == "beta content"


def test_load_folder_ignores_missing_folder():
    assert load_folder("/nonexistent-folder-xyz") == []


def test_read_file_utf8(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("caf\u00e9", encoding="utf-8")
    assert read_file(str(path)) == "caf\u00e9"


def test_pdf_without_pypdf_returns_empty_string(monkeypatch):
    import builtins

    import local_rag.chunk as chunk_module

    real_import = builtins.__import__

    def fake_import(name, *args, **kwargs):
        if name == "pypdf":
            raise ImportError("no pypdf")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    assert chunk_module._read_pdf_file("whatever.pdf") == ""
