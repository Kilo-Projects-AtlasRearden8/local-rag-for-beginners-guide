# Local RAG for Beginners Guide

Ask questions across your own documents — with a local AI that never leaves your computer.

This is a beginner-friendly manual plus a tiny, local-first Python tool for authors and researchers who want to query their own folders of text, Markdown, and PDF files using Ollama. No cloud upload, no account, no credit card, and nothing is ever sent off your machine.

Written by Dylan Asdale, a registered nurse turned AI author and founder of Asdale Dynamics, LLC (Indiana, formed October 2026). Asdale Dynamics publishes beginner-friendly AI education, books, and practical tools — explained plainly, step by step, never condescending. Credit: Asdale Dynamics, LLC.

## What this is

If you keep drafts, notes, and research in folders and today you search them by hand (Ctrl+F, opening file after file) — or worse, paste private text into public web bots — this guide is for you. It shows you how to ask a question like *"which chapter cites the 2023 CDC hand-hygiene study?"* and get an answer backed by citations to the actual files and paragraphs it came from.

Included:

* `docs/` — step-by-step beginner manual (setup, querying, printable worksheet, privacy)
* `site/` — static HTML version of the manual; open it in any browser, works offline
* `local_rag/` — small Python package that reads your documents, finds the most relevant parts, and asks your local Ollama model
* `tests/` — automated tests that run without internet or Ollama

## Usage

### 1. Install Ollama

Ollama runs AI models entirely on your own computer. Download it from https://ollama.com and install it, or use the install script:

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh
```

Start Ollama running in the background:

```bash
ollama serve
```

Leave that terminal window open while you use the tool. Then pull a small, fast model (about 2 GB; you only do this once):

```bash
ollama pull llama3.2:3b
```

### 2. Install the local query tool

Python 3.9 or newer is all you need. From this folder:

```bash
# macOS / Linux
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

If you also have PDFs to query, install the optional PDF helper:

```bash
pip install ".[pdf]"
```

### 3. Put your documents in one folder

```bash
mkdir -p ~/my_documents
# Copy your .txt, .md, and .pdf files into ~/my_documents/
```

Start small — ten to twenty files is a perfect first batch.

### 4. Query your documents

Make sure `ollama serve` is still running, then ask your question:

```bash
python -m local_rag.query --folder ~/my_documents \
  --question "which chapter cites the 2023 CDC hand-hygiene study?" \
  --model llama3.2:3b
```

Example output:

```
Answer: Chapter 3 cites the 2023 CDC hand-hygiene study in the infection-control section, and Chapter 7 returns to it in the conclusion.

Sources:
  - chapter_3_draft.md (paragraph 2)
  - chapter_7_draft.md (paragraph 9)
```

### 5. Read the full manual

Open `site/index.html` in your browser, or read the Markdown in `docs/`.

## Requirements

* Python 3.9+
* Ollama running locally (`ollama serve`) with at least one model pulled (`ollama pull llama3.2:3b`)
* Your own documents — this repo contains no personal data

## Credits and license

Written by Dylan Asdale for Asdale Dynamics, LLC. Beginner-friendly AI education, books, and guides.

Copyright (c) 2026 Asdale Dynamics, LLC. Licensed under the MIT License. See `LICENSE`.
