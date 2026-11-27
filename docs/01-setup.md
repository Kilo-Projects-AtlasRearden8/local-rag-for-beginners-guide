# 1. Set Up Local AI on Your Computer

This guide shows you how to ask questions across your own documents using Ollama, a free program that runs AI models entirely on your own computer. Nothing is uploaded to the cloud, you do not need an account, and you do not need to be a programmer.

This manual is written by Dylan Asdale for Asdale Dynamics, LLC, and is part of our beginner-friendly AI education series.

## What you need

* A Windows or Mac computer (Linux works too)
* An internet connection only for the initial download
* About 2–4 gigabytes of free disk space for the AI model
* Your own documents: text files (.txt), Markdown files (.md), or PDFs (.pdf)

You do not need a powerful gaming computer. A model like llama3.2:3b runs well on most laptops made in the last several years.

## Step 1: Install Ollama

Ollama is the program that downloads and runs the AI model locally. Think of it as a local version of a chatbot that never phones home.

1. Go to https://ollama.com and download Ollama for your operating system.
2. Open the downloaded file and follow the installer prompts.
3. Once installed, open your terminal (Command Prompt or PowerShell on Windows, Terminal on Mac) and type:

```bash
ollama serve
```

You should see a message saying the server is running. Leave that terminal window open while you use the tool. If you close it, Ollama stops.

On Mac, Ollama often places an icon in your menu bar instead. Either way, as long as Ollama is running, you are good to go.

## Step 2: Download a model

Ollama works with models, which are the actual AI brains. For this beginner guide we recommend `llama3.2:3b` — it is small, fast, and free, and it answers questions about your documents well.

In your terminal, run:

```bash
ollama pull llama3.2:3b
```

This downloads the model to your computer. The file is roughly 2 gigabytes, so this step takes a few minutes depending on your internet speed. You only need to do it once.

To see which models you have installed:

```bash
ollama list
```

If you ever want to try a different model later, you can run `ollama pull` again with another name, such as `llama3.2:1b` (smaller, faster, less precise) or `llama3.1:8b` (bigger, slower, more precise).

## Step 3: Install the query tool

This repository includes a tiny Python program that reads your documents, finds the most relevant parts, and sends them to Ollama with your question.

Python comes pre-installed on Mac and most Linux computers. On Windows, download it from https://python.org if you do not already have it.

From this folder, run:

```bash
# Mac / Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Windows
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

This creates a virtual folder (`.venv`) that holds the tool's dependencies so nothing else on your computer is affected. The only required dependency for basic text and Markdown files is already in Python's standard library. If you also want to read PDF files, install the optional helper:

```bash
pip install ".[pdf]"
```

## Step 4: Gather your documents in one folder

Create a folder for the documents you want to query. For example:

```bash
mkdir -p ~/my_documents
```

Copy your drafts, notes, research printouts, and other files into that folder. Supported types:

* `.txt` — plain text notes
* `.md` — Markdown notes
* `.pdf` — PDFs (requires `pip install ".[pdf]"`)

There is no limit enforced by the tool, but start small: ten to twenty files is a good first batch. The tool reads file names and file contents only from your computer. It never uploads anything.

## Step 5: Test that everything works

Make sure Ollama is still running (`ollama serve` in one terminal), then run a query:

```bash
python -m local_rag.query --folder ~/my_documents --question "what is this project about?" --model llama3.2:3b
```

You should see an answer based on your documents, followed by a short list of source files. If you get an error saying Ollama cannot be reached, check that `ollama serve` is running in another terminal window.

## What comes next

Once setup is done, move on to [Query Your Documents](02-query-your-documents.md) for example questions, tips for better answers, and troubleshooting.

If you prefer a printable planning sheet, see [Printable Worksheet](03-printable-worksheet.md). For details on what stays on your computer and what does not, see [Privacy and Safety](04-privacy-and-safety.md).

---

Written by Dylan Asdale for Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC.
