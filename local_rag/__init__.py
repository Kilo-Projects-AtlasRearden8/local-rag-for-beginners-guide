"""Local RAG for beginners: query your own documents with Ollama, privately."""

from .chunk import chunk_text, load_folder
from .cite import cite_chunk
from .query import build_context, ask_ollama
from .score import score_chunks

__all__ = [
    "chunk_text",
    "load_folder",
    "cite_chunk",
    "build_context",
    "ask_ollama",
    "score_chunks",
]
