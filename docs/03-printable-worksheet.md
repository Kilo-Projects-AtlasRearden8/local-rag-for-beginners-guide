# 3. Printable Worksheet

Print this worksheet and fill it out by hand as you set up your local document query system. It helps you keep track of which folders you indexed, which questions you asked, and which answers you still need to verify.

This worksheet is written by Dylan Asdale for Asdale Dynamics, LLC, and is part of our beginner-friendly AI education series.

## Part A: Setup checklist

Tick each box when you finish the step.

- [ ] Ollama is installed from https://ollama.com
- [ ] `ollama serve` is running (terminal window left open)
- [ ] Model downloaded: `ollama pull llama3.2:3b`
- [ ] `ollama list` shows the model installed
- [ ] Python virtual environment created: `python3 -m venv .venv`
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] Optional PDF support installed: `pip install ".[pdf]"` (only if you have PDFs)
- [ ] Test query ran successfully and returned an answer

My Ollama model: _______________________

Date set up: __________________________

## Part B: Your document folders

List each folder you want to query, what is in it, and how many files it contains.

| Folder path | What is in this folder | File types | Number of files |
|-------------|------------------------|------------|-----------------|
|             |                        |            |                 |
|             |                        |            |                 |
|             |                        |            |                 |
|             |                        |            |                 |

Only include files you own or have the right to use. This tool reads from your computer and uploads nothing.

## Part C: Questions to ask

Write the questions you want answered across your documents. After you run each query, note whether the answer came from your files and which source file backed it up.

| # | Question | Answer found? (Y/N) | Source file cited | Verified in source? (Y/N) |
|---|----------|---------------------|-------------------|---------------------------|
| 1 |          |                     |                   |                           |
| 2 |          |                     |                   |                           |
| 3 |          |                     |                   |                           |
| 4 |          |                     |                   |                           |
| 5 |          |                     |                   |                           |

Tips:
* Start with questions whose answers you already know, so you can check the tool's accuracy.
* If an answer is missing, try rephrasing with words from your documents.
* Always check the cited paragraph before using an answer in a draft.

## Part D: Answers to verify

Copy answers here that you plan to use in a book, article, or research project, then check each one against the source file.

Answer 1:

______________________________________________________________________________

Source: _______________________ Paragraph: ___________ Checked: [ ]

Answer 2:

______________________________________________________________________________

Source: _______________________ Paragraph: ___________ Checked: [ ]

Answer 3:

______________________________________________________________________________

Source: _______________________ Paragraph: ___________ Checked: [ ]

## Part E: Running a query (copy-paste command)

Use this template every time you query your documents.

```bash
source .venv/bin/activate           # Mac / Linux
# .venv\Scripts\Activate.ps1        # Windows

python -m local_rag.query \
  --folder <YOUR FOLDER PATH> \
  --question "<YOUR QUESTION>" \
  --model llama3.2:3b
```

## Part F: Notes and next steps

Ideas for new folders to index:

______________________________________________________________________________

Questions that still need better answers:

______________________________________________________________________________

Other guides in this series:

* [Set Up Local AI on Your Computer](01-setup.md)
* [Query Your Documents](02-query-your-documents.md)
* [Privacy and Safety](04-privacy-and-safety.md)

---

Printing tips: open this page in your browser from `site/worksheet.html` and press Ctrl+P (or Cmd+P). Choose "Background graphics: off" to save ink.

Written by Dylan Asdale for Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC.
