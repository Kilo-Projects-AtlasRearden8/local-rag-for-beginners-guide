# 2. Query Your Documents

Now that Ollama and the query tool are set up, you can start asking questions across your own files. This section walks through running the tool, choosing good questions, reading the answers, and fixing common problems.

This manual is written by Dylan Asdale for Asdale Dynamics, LLC, and is part of our beginner-friendly AI education series.

## How the tool works under the hood

You do not need to understand the internals to use the tool, but a short mental model helps you get better answers.

When you ask a question, the tool:

1. Reads every supported file (.txt, .md, and optionally .pdf) in your folder.
2. Splits each file into small chunks, usually a few paragraphs each.
3. Scores each chunk by how many words it shares with your question.
4. Picks the top chunks (five by default) and bundles them into a message to Ollama.
5. Asks Ollama to answer using only that bundled context.
6. Prints the answer, plus a list of source files so you can verify where the information came from.

Because the answer is built from your actual documents, the tool can cite chapter and paragraph numbers instead of guessing. And because Ollama runs locally, your drafts never leave your computer.

## Running a query

Open your terminal, activate the virtual environment if it is not already active, and run:

```bash
# Mac / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\Activate.ps1
```

Then run the query:

```bash
python -m local_rag.query --folder ~/my_documents --question "your question here" --model llama3.2:3b
```

Replace `~/my_documents` with the path to your documents folder, and replace the question with whatever you want to know.

Example output:

```
Answer: Chapter 3 cites the 2023 CDC hand-hygiene study in the infection-control section, and Chapter 7 returns to it in the conclusion.

Sources:
  - chapter_3_draft.md (paragraph 2)
  - chapter_7_draft.md (paragraph 9)
```

If no chunks match your question well, the tool says so and suggests adding more files or rephrasing the question.

## Keeping your document folder organized

The tool reads every supported file in the folder you point it at, so a tidy folder gives clearer answers. A few habits that help:

* **One project, one folder.** Keep the drafts and research for one book or article together, rather than mixing years of writing in a single giant folder. The tool scores every chunk against your question, so unrelated files add noise.
* **Use clear file names.** `chapter_3_draft.md` is easier to trust in the Sources list than `document_final_v2_REALLYFINAL.md`.
* **Remove old duplicates.** If you have five copies of the same chapter, the tool may cite all five, which clutters the answer. Keep the current version in the query folder and archive older versions elsewhere.
* **Start small.** Ten to twenty files is a perfect first batch. You can add more folders later, or run the tool against a different folder entirely by changing `--folder`.

## Tips for asking better questions

The tool works best with specific questions that point to something likely to be in your documents.

**Good questions:**

* "Which chapter mentions the hand-hygiene study?"
* "What does chapter 2 say about medication dosages?"
* "Where did I define the word 'resiliency' in my notes?"

**Questions that are harder for this tool:**

* "What is the meaning of life?" (unless your documents discuss it)
* "Summarize everything I have ever written" (the tool only sees a few chunks at a time)
* "What will happen in chapter 12?" (if chapter 12 is not written yet)

If an answer seems thin, try rephrasing with words that probably appear in your files. Instead of "How did the protagonist feel?", try "protagonist fear anxiety chapter 4".

## Choosing a model

You chose the model when you ran `ollama pull llama3.2:3b`. To use a different model, pass it with `--model`:

```bash
python -m local_rag.query --folder ~/my_documents --question "what is chapter 3 about?" --model llama3.2:1b
```

* `llama3.2:1b` — smallest and fastest, good for quick checks on older computers.
* `llama3.2:3b` — the default for this guide; a good balance of speed and accuracy.
* `llama3.1:8b` — larger and more precise, but slower and uses more memory.

You can see installed models anytime with `ollama list`.

## Reading the sources

Each answer is followed by a Sources section. These are the files and paragraph numbers the tool used as context. Open the source file and look at the paragraph to verify the answer yourself. This is especially useful when you are working with drafts, because it is easy to forget which version of a sentence made it into which chapter.

If a source citation surprises you — for example, the tool cites a file you thought was irrelevant — open that file and read the cited paragraph. Chunks overlap slightly, so a paragraph may be cited even when only a few words match.

## Troubleshooting

**Error: Could not reach Ollama at http://localhost:11434**

Ollama is not running. Open a terminal and run `ollama serve`, then try again. Keep that terminal window open while you query.

**Error: model 'llama3.2:3b' not found**

You have not downloaded the model yet. Run `ollama pull llama3.2:3b`, or use a model name from `ollama list`.

**The answer says no relevant chunks were found**

Either your folder has no supported files, or none of the words in your question appear in your documents. Check the folder path, confirm your files end in .txt, .md, or .pdf, and try rephrasing the question with vocabulary from your files.

**The answer seems to ignore part of my question**

The tool sends the top five matching chunks. If your documents are very long, the most relevant parts might not all fit. Try asking a narrower question about one chapter or topic at a time.

**PDF files are skipped**

PDF support requires the optional `pypdf` package. Install it with `pip install ".[pdf]"` and run the query again. Some PDFs (scanned images without a text layer) cannot be read this way.

## Keep going

For a printable planning sheet to track your folders, questions, and answers, see [Printable Worksheet](03-printable-worksheet.md). To understand exactly what stays on your computer, see [Privacy and Safety](04-privacy-and-safety.md). To return to the beginning, see [Set Up Local AI on Your Computer](01-setup.md).

---

Written by Dylan Asdale for Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC.
