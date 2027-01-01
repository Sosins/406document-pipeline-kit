# 1406 general textbooks — acquisition status correction

Date: 2027-01-01

## Purpose

This addendum reconciles the public catalog with the actual acquisition work recorded in the private project repository. It supersedes earlier statements in the README and discovery/coverage notes that described the ten general textbooks as not yet acquired or their direct PDF links as pending.

## Verified acquisition state

All ten general textbooks in the current 1406 mathematics-track academic-record scope have been acquired from official Growth pages, fingerprinted, and recorded in the machine-readable register:

- [catalog/1406-general-textbook-acquisition-status-2027-01-01.json](../catalog/1406-general-textbook-acquisition-status-2027-01-01.json)

The register contains for each title: book code, title, grade, printing, official landing page, direct official PDF URL, original byte count, page count, SHA-256, normalized-copy fingerprint where available, acquisition state, rights state, and visual QA status.

Summary:
- 10/10 official PDFs acquired and fingerprinted in personal staging.
- 0/10 binaries mirrored in this public repository.
- All ten require rights-holder permission before reproduction/online publication according to the rights notices reviewed.
- The correct Grade 11 Religion 2 edition is code 111204 (tenth printing 1405), not the Humanities edition 111205 found in the earlier private archive.
- Preliminary contact-sheet review was completed for all ten; high-resolution review remains pending for English 2 p.13, English 3 p.13, and Health and Hygiene p.160.

## Why binaries are not mirrored

The fact that an official PDF is freely downloadable does not establish permission to redistribute it. The reviewed printed notices require permission from the rights holder/issuing organization for reproduction and online publication. Therefore this repository stores metadata and official source links only. The PDF files remain in temporary personal staging and are not included in Git history.

## Pipeline and quota implications

This update avoids repeating discovery and fingerprinting work in future sessions: the public register now contains the exact source URLs and hashes. It does not itself eliminate the need to download a binary for a fresh processing environment. Where local staging remains available, the pipeline should reuse that copy; otherwise it should fetch from the official source only when necessary. No GitHub Actions workflow was triggered intentionally as part of this metadata-only correction.

## Remaining work

1. Complete high-resolution visual inspection of the three flagged pages.
2. Extract and validate the table of contents/chapter structure for all ten books.
3. Refresh the older general textbook coverage matrix so it references this acquisition register rather than stale pending states.
4. Obtain explicit rights-holder permission before considering any public binary mirror.
