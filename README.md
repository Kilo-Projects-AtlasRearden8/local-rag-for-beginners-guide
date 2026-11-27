# Local RAG for Beginners Guide

Query your own documents with local AI (Ollama) — no cloud upload, no account, no credit card. A beginner-friendly manual plus a tiny local-first Python tool, written for authors and researchers who are not developers.

Created by Dylan Asdale, founder of Asdale Dynamics, LLC (Indiana, formed October 2026). Asdale Dynamics publishes beginner-friendly AI education, books, and practical tools. Credit: Asdale Dynamics, LLC.

## What this is

This guide walks you through asking questions across your own folders of text, Markdown, and PDF files using Ollama, which runs large language models entirely on your own computer. Nothing leaves your machine.

Included:

* `docs/` — step-by-step beginner manual (setup, querying, printable worksheet, privacy)
* `site/` — static HTML version of the manual, works offline once opened
* `local_rag/` — small Python package that scores and cites your documents locally
* `tests/` — automated tests that run without internet or Ollama

## Usage

### 1. Install Ollama

Download from https://ollama.com and install it, or run:

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh
```

Start Ollama:

```bash
ollama serve
```

Pull a small model (about 1.4 GB):

```bash
ollama pull llama3.2:3b
```

### 2. Install the local tool

```bash
# From this folder
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Put your documents in one folder

```bash
mkdir -p my_documents
# copy your .txt, .md, and .pdf files into my_documents/
```

### 4. Query your documents

```bash
python -m local_rag.query --folder my_documents --question "which chapter cites the 2023 CDC hand-hygiene study?" --model llama3.2:3b
```

Example output:

```
Answer: Chapter 3 cites the 2023 CDC hand-hygiene study in the infection-control section.
Sources:
  - chapter_3_draft.md (paragraph 2)
  - research_notes.txt (paragraph 1)
```

### 5. Read the full manual

Open `site/index.html` in your browser, or read the Markdown in `docs/`.

## Requirements

* Python 3.9+
* Ollama running locally with at least one model pulled
* Your own documents (this repo contains no personal data)

## Credits and license

Written by Dylan Asdale for Asdale Dynamics, LLC. Beginner-friendly AI education, books, and guides.

Copyright (c) 2026 Asdale Dynamics, LLC. Licensed under the MIT License. See `LICENSE`.
