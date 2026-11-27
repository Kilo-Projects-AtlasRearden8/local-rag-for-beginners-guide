# STATUS

## What was built

A beginner manual plus a tiny local-first tool for authors and researchers who want to query their own documents with local AI (Ollama) and no cloud upload. Created by Dylan Asdale for Asdale Dynamics, LLC (Indiana, formed October 2026).

Built in `/workspace/kilo-lab/local-rag-for-beginners-guide`:

* `idea.md` — problem statement, audience, alternatives, verdict (VERDICT: BUILD)
* `README.md` — overview plus a Usage section with copy-paste commands; rewritten in a warm, plain-English beginner voice; credits Asdale Dynamics, LLC
* `LICENSE` — MIT License, copyright line `Copyright (c) 2026 Asdale Dynamics, LLC`
* `pyproject.toml`, `requirements.txt` — packaging; standard library only at runtime (urllib for Ollama); optional `pypdf` for PDFs
* `local_rag/` — Python package:
  * `chunk.py` — read .txt/.md/.pdf files, split into numbered overlapping chunks
  * `score.py` — keyword-overlap relevance scoring, deterministic tie-breaking
  * `cite.py` — source citation formatting with deduplication
  * `query.py` — CLI (`python -m local_rag.query --folder ... --question ... --model ...`) that calls the local Ollama chat API and prints answer + sources
* `tests/` — 25 offline pytest tests (test_chunk, test_score, test_cite, test_query); network calls faked; no Ollama required
* `docs/` — 4 real Markdown docs, 3068 words total:
  * `01-setup.md`, `02-query-your-documents.md`, `03-printable-worksheet.md`, `04-privacy-and-safety.md`
* `site/` — static HTML site (5 pages + shared style.css) with working local links; offline-readable once opened
* `STATUS.md` — this file

## How to run it

Prerequisites: Python 3.9+, Ollama running locally with a model pulled.

```bash
# 1. Install Ollama from https://ollama.com, then:
ollama serve
ollama pull llama3.2:3b

# 2. Install the query tool
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# (Windows: .venv\Scripts\Activate.ps1)
# optional PDF support: pip install ".[pdf]"

# 3. Ask a question across your documents
python -m local_rag.query --folder ~/my_documents \
  --question "which chapter cites the 2023 CDC hand-hygiene study?" \
  --model llama3.2:3b
```

Run the tests offline:

```bash
python3 -m pytest tests/
```

Read the manual: open `site/index.html` in a browser, or read `docs/`.

## Verification results

* `python3 -m pytest tests/` — 25 passed, 0 failed (fully offline; no Ollama or network required)
* `python3 -m py_compile local_rag/*.py tests/*.py` — all files compile
* CLI smoke test — against a temporary folder with two sample files, the tool located relevant chunks, printed source citations (`chapter_3_draft.md (#1)`, `chapter_3_draft.md (#2)`), and exited with a clear message when Ollama was not running (exit code 1)
* Local link check — every internal `href` in `site/*.html` resolves to an existing file; `style.css` present
* Docs word count — 3068 words across 4 docs (requirement: 3+ docs, 3000+ words)
* Quality-gate scan — no stubs, TODOs, placeholders, secrets, API keys, or personal data in repo files; no `.github/workflows` directory

## Known gaps

* Ollama and a model must be installed and running separately; end-to-end answering requires `ollama serve` and a pulled model (verified behavior when unavailable: clear error message, exit code 1)
* PDF text extraction requires `pip install ".[pdf]"` (pypdf); scanned PDFs without a text layer cannot be read
* The tool sends the top 5 matching chunks as context; very long documents may need narrower questions
* No scheduler, no GUI, no web server — terminal-based tool plus a static HTML manual
* No git remote; nothing was pushed or published (per instructions)
