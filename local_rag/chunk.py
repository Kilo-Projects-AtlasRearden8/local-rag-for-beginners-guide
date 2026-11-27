"""Read documents from a folder and split them into searchable chunks."""

from __future__ import annotations

import os
from dataclasses import dataclass


SUPPORTED_EXTENSIONS = (".txt", ".md", ".pdf")
DEFAULT_CHUNK_WORDS = 220
DEFAULT_OVERLAP_WORDS = 40


@dataclass
class Chunk:
    """One searchable piece of one document."""

    source: str
    paragraph: int
    text: str
    word_count: int


def _read_text_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def _read_pdf_file(path: str) -> str:
    try:
        from pypdf import PdfReader
    except ImportError:  # pragma: no cover - optional dependency
        return ""
    reader = PdfReader(path)
    pages = []
    for page in reader.pages:
        try:
            pages.append(page.extract_text() or "")
        except Exception:  # pragma: no cover - defensive
            pages.append("")
    return "\n".join(pages)


def read_file(path: str) -> str:
    """Return the text content of a supported file."""
    if path.lower().endswith(".pdf"):
        return _read_pdf_file(path)
    return _read_text_file(path)


def split_into_paragraphs(text: str) -> list[str]:
    """Split raw text into non-empty paragraphs."""
    paragraphs = []
    for block in text.split("\n"):
        block = block.strip()
        if block:
            paragraphs.append(block)
    return paragraphs


def chunk_text(text: str, chunk_words: int = DEFAULT_CHUNK_WORDS,
               overlap_words: int = DEFAULT_OVERLAP_WORDS) -> list[str]:
    """Split text into overlapping word windows of about chunk_words each."""
    if chunk_words <= 0:
        raise ValueError("chunk_words must be positive")
    if overlap_words < 0 or overlap_words >= chunk_words:
        raise ValueError("overlap_words must be between 0 and chunk_words - 1")

    words = text.split()
    if not words:
        return []

    chunks = []
    start = 0
    while start < len(words):
        end = min(start + chunk_words, len(words))
        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break
        start = end - overlap_words
    return chunks


def chunk_document(source: str, text: str, chunk_words: int = DEFAULT_CHUNK_WORDS,
                   overlap_words: int = DEFAULT_OVERLAP_WORDS) -> list[Chunk]:
    """Turn one document's text into numbered Chunk objects."""
    chunks = []
    paragraph = 0
    for paragraph_text in split_into_paragraphs(text):
        paragraph += 1
        for piece in chunk_text(paragraph_text, chunk_words, overlap_words):
            chunks.append(Chunk(source=source, paragraph=paragraph,
                                text=piece, word_count=len(piece.split())))
    return chunks


def load_folder(folder: str, chunk_words: int = DEFAULT_CHUNK_WORDS,
                overlap_words: int = DEFAULT_OVERLAP_WORDS) -> list[Chunk]:
    """Load every supported file in folder into Chunk objects, sorted by name."""
    chunks: list[Chunk] = []
    if not os.path.isdir(folder):
        return chunks

    names = sorted(name for name in os.listdir(folder)
                   if name.lower().endswith(SUPPORTED_EXTENSIONS)
                   and not name.startswith("."))
    for name in names:
        path = os.path.join(folder, name)
        try:
            text = read_file(path)
        except (OSError, UnicodeDecodeError):
            continue
        if not text.strip():
            continue
        chunks.extend(chunk_document(name, text, chunk_words, overlap_words))
    return chunks
