# Cloud-first PDF text extraction

## Objective

Run parsing in a cloud runtime from this public repository. A laptop may be used only to acquire source files and transfer eligible files to their approved storage location. The repository is source code and documentation; it is not itself a compute runtime.

## Current repository baseline

- Fourteen mathematics-track STEM textbook PDFs are already stored under `sources/textbooks/`.
- Ten general academic-record textbook PDFs were acquired and fingerprinted in private staging, but their printed rights notices require rights-holder permission for reproduction and online publication. They are not eligible for transfer to this public repository unless that permission is obtained.
- Examination archive records are catalogued with official URLs; binaries remain unmirrored pending redistribution permission.
- Private study records, extracted private full text, user-specific atlas outputs, schedules, scores, and Git history must not be copied into this public repository.

## Install

Use Python 3.10+ in a disposable cloud job/container:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-extraction.txt
```

## Run

Extract all PDFs already present in the public textbook source tree:

```sh
python tools/extract_pdf_text.py sources/textbooks --output-dir /workspace/derived/textbook-text
```

Or provide mounted input files explicitly:

```sh
python tools/extract_pdf_text.py /mnt/input/book-a.pdf /mnt/input/book-b.pdf --output-dir /workspace/derived/text
```

Outputs are UTF-8 plain text, page-level JSONL, and a metadata JSON file per PDF. The metadata records the source SHA-256, page count, empty-text pages, page errors, PDF metadata, and extraction timestamp. Use `--overwrite` only when intentionally replacing prior outputs.

## Publication and privacy gate

Extraction does not grant redistribution rights. Keep generated full text in ephemeral/private job storage unless the exact source and derivative publication rights are documented. Do not commit full-text dumps, personal records, logs, caches, or artifacts containing private data. Publicly commit only neutral metadata and derived structures that have passed the project's rights and privacy review.

## Runtime requirement

A cloud VM, container runner, or authorized hosted job must clone this repository and execute the command. GitHub repository hosting does not execute Python by itself. This runbook does not create a paid cloud resource, configure credentials, or trigger GitHub Actions. Choose and authorize a cloud runtime before production execution.

## Limitations

- This is text-layer extraction, not OCR.
- Image-only pages may yield empty text.
- Reading order, Persian/Arabic shaping, tables, equations, and multi-column layouts require QA.
- Compare page counts and hashes with the acquisition manifest; inspect empty pages and extraction errors.
- Do not treat successful extraction as content accuracy or completeness verification.
