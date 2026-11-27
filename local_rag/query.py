"""Build an Ollama prompt and query a local model for an answer."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from typing import Optional

from .chunk import Chunk
from .cite import cite_chunk
from .score import score_chunks

DEFAULT_HOST = "http://localhost:11434"
DEFAULT_MODEL = "llama3.2:3b"
DEFAULT_TOP_K = 5
DEFAULT_CHUNK_WORDS = 400


def build_context(chunks: list[Chunk], question: str, top_k: int = DEFAULT_TOP_K) -> str:
    """Compose the top-scoring chunks into a context block with citations.

    Returns an empty string when no chunks are available.
    """
    if not chunks:
        return ""

    ranked = score_chunks(chunks, question)
    top = [item for item in ranked if item[1] > 0][:top_k]
    if not top:
        top = ranked[:top_k]

    blocks = []
    for chunk, _score in top:
        blocks.append(f"[{cite_chunk(chunk)}] {chunk.text}")
    return "\n\n".join(blocks)


def build_prompt(context: str, question: str) -> str:
    """Compose the full prompt sent to the local Ollama model."""
    return (
        "You answer questions using only the provided document context. "
        "Answer in plain English. If the answer is not in the context, say so. "
        "Do not make up citations.\n\n"
        f"CONTEXT:\n{context}\n\n"
        f"QUESTION: {question}\n\n"
        "ANSWER:\n"
    )


def ask_ollama(question: str, chunks: list[Chunk], *,
               model: str = DEFAULT_MODEL, host: str = DEFAULT_HOST,
               top_k: int = DEFAULT_TOP_K, timeout: float = 120.0,
               context: Optional[str] = None) -> str:
    """Ask Ollama for an answer grounded in chunks.

    Returns the answer text, or an error message when Ollama cannot be reached.
    """
    if context is None:
        context = build_context(chunks, question, top_k)
    if not context:
        return ("No relevant document chunks were found. Add .txt, .md, or "
                ".pdf files to the folder and try again.")

    prompt = build_prompt(context, question)
    payload = {
        "model": model,
        "messages": [
            {"role": "system",
             "content": "You are a careful research assistant. Use only the "
                        "provided context and cite sources by file name."},
            {"role": "user", "content": prompt},
        ],
        "stream": False,
    }

    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        f"{host.rstrip('/')}/api/chat",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8")
    except urllib.error.URLError as exc:
        return (f"Could not reach Ollama at {host}. Is `ollama serve` running? "
                f"({exc})")
    except OSError as exc:  # pragma: no cover - network edge cases
        return f"Ollama request failed: {exc}"

    try:
        reply = json.loads(body)
    except json.JSONDecodeError:
        return "Ollama returned an invalid response."

    message = reply.get("message", {})
    answer = message.get("content", "").strip()
    if not answer:
        return "Ollama returned an empty answer."
    return answer


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m local_rag.query",
        description="Ask a question across your local documents using Ollama.",
    )
    parser.add_argument("--folder", required=True,
                        help="Folder containing .txt, .md, or .pdf files")
    parser.add_argument("--question", required=True, help="Question to ask")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Ollama model")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Ollama host")
    parser.add_argument("--top-k", type=int, default=DEFAULT_TOP_K,
                        help="Number of document chunks to use as context")
    args = parser.parse_args(argv)

    from .chunk import load_folder

    chunks = load_folder(args.folder)
    answer = ask_ollama(args.question, chunks,
                        model=args.model, host=args.host, top_k=args.top_k)
    print(answer)

    ranked = score_chunks(chunks, args.question)
    sources = [cite_chunk(chunk, short=True)
               for chunk, score in ranked[:args.top_k] if score > 0]
    if sources:
        print("\nSources:")
        for source in sources:
            print(f"  - {source}")
    return 0 if not answer.startswith(("Could not", "No relevant", "Ollama")) else 1


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
