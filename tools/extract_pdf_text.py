#!/usr/bin/env python3
"""Deterministic, page-aware PDF text extraction for the 1406 document pipeline.

The tool reads PDFs from any mounted/local path and writes derived artifacts only
to an explicitly selected output directory. It never uploads or publishes data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from pypdf import PdfReader
except ImportError as exc:  # pragma: no cover - exercised in deployment
    raise SystemExit("Missing dependency: install with 'python -m pip install -r requirements-extraction.txt'") from exc


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def extract_pdf(source: Path, output_dir: Path, *, overwrite: bool = False) -> dict[str, Any]:
    source = source.expanduser().resolve()
    output_dir = output_dir.expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError(f"Input PDF not found: {source}")
    if source.suffix.lower() != ".pdf":
        raise ValueError(f"Input is not a .pdf file: {source}")

    output_dir.mkdir(parents=True, exist_ok=True)
    stem = source.stem
    text_path = output_dir / f"{stem}.txt"
    pages_path = output_dir / f"{stem}.pages.jsonl"
    metadata_path = output_dir / f"{stem}.metadata.json"
    targets = (text_path, pages_path, metadata_path)
    if not overwrite and any(path.exists() for path in targets):
        raise FileExistsError("Output exists; pass --overwrite to replace it")

    reader = PdfReader(str(source), strict=False)
    if reader.is_encrypted:
        try:
            reader.decrypt("")
        except Exception as exc:
            raise ValueError("Encrypted PDF cannot be opened with an empty password") from exc

    page_records: list[dict[str, Any]] = []
    text_chunks: list[str] = []
    empty_pages: list[int] = []
    for index, page in enumerate(reader.pages, start=1):
        try:
            page_text = page.extract_text(extraction_mode="layout") or ""
        except TypeError:  # compatibility with older pypdf versions
            page_text = page.extract_text() or ""
        except Exception as exc:
            page_text = ""
            page_error = f"{type(exc).__name__}: {exc}"
        else:
            page_error = None
        page_text = page_text.replace("\r\n", "\n").replace("\r", "\n")
        if not page_text.strip():
            empty_pages.append(index)
        page_records.append({
            "page": index,
            "text": page_text,
            "character_count": len(page_text),
            "empty": not bool(page_text.strip()),
            "error": page_error,
        })
        text_chunks.append(f"\n\n===== PDF PAGE {index} =====\n\n{page_text}")

    full_text = "".join(text_chunks).lstrip()
    text_path.write_text(full_text, encoding="utf-8")
    with pages_path.open("w", encoding="utf-8", newline="\n") as stream:
        for record in page_records:
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")

    info = reader.metadata
    pdf_metadata = {}
    if info:
        for key, value in info.items():
            pdf_metadata[str(key)] = str(value) if value is not None else None

    result = {
        "schema_version": "1.0.0",
        "source_filename": source.name,
        "source_bytes": source.stat().st_size,
        "source_sha256": sha256_file(source),
        "page_count": len(reader.pages),
        "extracted_character_count": len(full_text),
        "empty_text_pages": empty_pages,
        "page_errors": [r["page"] for r in page_records if r["error"]],
        "pdf_metadata": pdf_metadata,
        "extracted_at_utc": datetime.now(timezone.utc).isoformat(),
        "outputs": {
            "text": text_path.name,
            "pages_jsonl": pages_path.name,
        },
        "notice": "Extraction is not OCR. Image-only pages may produce empty text; inspect and OCR separately where permitted.",
    }
    metadata_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path, help="PDF file(s) or directories to scan recursively")
    parser.add_argument("--output-dir", required=True, type=Path, help="Destination for extracted text and metadata")
    parser.add_argument("--overwrite", action="store_true", help="Replace existing outputs")
    args = parser.parse_args()

    sources: list[Path] = []
    for item in args.inputs:
        if item.is_dir():
            sources.extend(sorted(p for p in item.rglob("*.pdf") if p.is_file()))
        else:
            sources.append(item)
    if not sources:
        parser.error("No PDF inputs found")

    failures = 0
    for source in sources:
        try:
            result = extract_pdf(source, args.output_dir, overwrite=args.overwrite)
            print(json.dumps({
                "source": result["source_filename"],
                "sha256": result["source_sha256"],
                "pages": result["page_count"],
                "characters": result["extracted_character_count"],
                "empty_pages": len(result["empty_text_pages"]),
            }, ensure_ascii=False))
        except Exception as exc:
            failures += 1
            print(f"ERROR {source}: {type(exc).__name__}: {exc}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
