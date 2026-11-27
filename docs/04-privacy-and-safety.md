# 4. Privacy and Safety

This guide is built around one idea: your documents should stay on your computer. This section explains what that means in practice, what the tool does and does not do, and the limits of using AI for writing and research.

This manual is written by Dylan Asdale for Asdale Dynamics, LLC. Dylan is a registered nurse turned AI author. Nothing in this guide is medical advice. If you are writing healthcare content, consult a qualified professional.

## Local-first by design

Ollama downloads AI models to your computer and runs them there. When you ask a question with this tool:

* Your document text is read only from your local folder.
* Relevant chunks are bundled into a prompt sent to Ollama on your own machine (http://localhost:11434 by default).
* The model generates an answer locally.
* Nothing is uploaded to Ollama's servers, to any cloud provider, or to Asdale Dynamics, LLC.
* No account, email address, or credit card is required.

This matters for unpublished drafts, personal journals, patient-adjacent notes (never actual patient records), and any writing you are not ready to share publicly.

## What the tool does not do

* It does not send your documents to a third-party AI service.
* It does not train on your writing.
* It does not create accounts in your name.
* It does not access the internet while answering, other than the one-time model download.

The network connection it makes is to `http://localhost:11434`, which is your own computer talking to itself.

## What you are still responsible for

AI can get things wrong. The tool answers using only your document chunks, but it can still misread a sentence, miss a detail, or present a citation slightly out of context. Always verify an answer against the source file before using it in a published book, article, or research project. The Sources section printed with each answer exists to make that verification quick.

This tool is not a fact-checker. If your documents contain an error, the tool may repeat that error confidently.

## Healthcare and medical writing

Dylan Asdale is a registered nurse, but this guide and tool are for education only. Never use this tool to analyze actual patient records, and never treat its output as medical advice, diagnosis, or treatment guidance. If your project involves health information, follow HIPAA and your institution's policies, and consult a qualified clinician.

## When not to use this tool

This tool is a research and writing aid, not a replacement for careful reading. Do not use it for:

* **Actual patient records.** Never upload or index protected health information. This tool is not a HIPAA-compliant system.
* **Legal or financial decisions.** It cannot interpret contracts, taxes, or regulations for you.
* **Questions about things not in your documents.** It only knows what your files say.
* **Final publication without checking.** Always verify the cited paragraph yourself.

When in doubt, read the source file. The tool is meant to help you find things faster, not to decide what is true.

## Keeping your setup safe

* Keep Ollama updated from https://ollama.com.
* Only run `ollama serve` on computers you control.
* Do not paste terminal commands you do not understand just because someone online suggested them.
* Back up your document folder regularly. The tool reads your files but does not edit or back them up.

## Words you might see

* **Local model** — an AI model that runs on your own hardware instead of a remote server.
* **Chunk** — a small piece of one document, used as context for a question.
* **Context** — the bundle of chunks sent with your question so the model can answer from your files.
* **Prompt** — the message, including your question and document chunks, sent to the model.
* **Source citation** — the file name and paragraph number the tool prints next to its answer.

## Where to go next

Return to [Query Your Documents](02-query-your-documents.md) for example questions, or print the [Printable Worksheet](03-printable-worksheet.md) to track your setup.

---

Written by Dylan Asdale for Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC.
