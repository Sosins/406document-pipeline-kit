# 406 Document Pipeline Kit

A public, source-first toolkit and catalog for educational document acquisition, validation, normalization, question-bank preparation, and reproducible document-processing workflows.

## Repository scope

This repository is intended for reusable tools, neutral schemas, public research, and a catalog of official educational-resource locations. It must not contain private study records, personal performance data, user-specific schedules, private repository content, credentials, or identifiable metadata.

## Official source catalog

The initial source registry is maintained in [catalog/official-sources.json](catalog/official-sources.json). The scoped [1406 mathematics-track resource register](catalog/1406-math-track-resource-register.json) lists the entrance-exam textbooks, academic-record subjects, and official exam-archive discovery targets. These catalogs record source locations and metadata; they do not mirror third-party PDFs.

- Iranian school textbooks: [chap.sch.ir](https://chap.sch.ir/) and [chap.oerp.ir](https://chap.oerp.ir/)
- National entrance examinations: [sanjesh.org](https://www.sanjesh.org/)
- National final examinations and correction guidance: [azmoon.medu.gov.ir](https://azmoon.medu.gov.ir/)

Fourteen mathematics-track textbooks across grades 10–12 have been independently acquired from the official textbook portal and published under [sources/textbooks](sources/textbooks/). Their provenance, hashes, validation results, and rights-review records are documented in the textbook manifests. On 2027-01-01, 138 examination resources (18 entrance-exam files and 120 final-exam files/audio resources) were independently acquired from official Sanjesh and Ministry pages. Their direct official URLs and validation metadata are catalogued, but examination binaries are not mirrored because redistribution permission has not yet been established. See the [exam acquisition report](docs/exam-archive-acquisition-2027-01-01.md). For every additional resource, confirm applicable publication permission and verify that the file is a public, non-personalized edition; free access alone does not establish redistribution permission.

## Acquisition workflow

1. Discover the resource on its official source.
2. Record its title, issuing body, academic year, subject, grade/field, exam session, source URL, and retrieval timestamp.
3. Verify that the downloaded file is the public, non-personalized edition.
4. Check document integrity, metadata, embedded files, annotations, forms, hidden text, OCR text, and images.
5. Record file size, MIME type, and SHA-256.
6. Publish the file only after redistribution permission and privacy checks are both cleared. Otherwise, publish catalog metadata and the official source link only.

## Privacy boundary

Zero personal-data disclosure is mandatory. Do not add personal names, account identifiers, contact details, candidate numbers, barcodes, answer sheets tied to an individual, scores, study plans, progress records, private logs, secrets, or private-repository artifacts. Do not import private Git history.

## License and source notices

Code licensing and educational-content redistribution rights are separate matters. A repository license does not grant rights to third-party textbooks, exam papers, answer keys, or correction guides. Each resource must retain its own provenance and permission status.

## Status

The repository contains 14 published textbook PDFs for grades 10–12. The exam archive catalog records 47 locally acquired official resources (45 normalized PDFs and 2 listening-audio files) for the 1402 second session, 1403/1404 first and second sessions, and 1405 entrance exams and Khordad 1403/1404 plus Tir 1405 final exams. Exam binaries remain off-repository pending documented redistribution permission; manual visual review is also pending.
## 1406 textbook coverage audit

The coverage audit distinguishes files already mirrored from editions still requiring independent acquisition and verification. It also records the grade-11 Religion 2 track mismatch (humanities code 111205 versus target mathematics-track code 111204). See the [coverage audit](docs/textbook-coverage-audit-2027-01-01.md) and its [machine-readable catalog](catalog/textbook-coverage-audit-2027-01-01.json). These records are metadata only; they do not imply that pending binaries have been acquired or published. All new binaries must be independently acquired from official sources and pass edition, integrity, privacy and publication checks.


The correct grade-11 Religion 2 PDF (code 111204, tenth printing 1405) has now been acquired from the official Growth page and identified. Its printed rights notice requires permission from the issuing organization for reproduction and online publication, so the binary is deliberately not mirrored pending that permission; its official link and verification fingerprint are in the coverage audit.


## 1406 resource completeness

See the [comprehensive 1406 resource completeness audit](docs/1406-resource-completeness-audit-2027-01-01.md) and [machine-readable coverage matrix](catalog/1406-resource-completeness-audit-2027-01-01.json). Current state: 14 specialized STEM textbook PDFs are mirrored; ten general academic-record textbooks are not yet represented as public PDFs; 141 entrance/final-exam archive records are indexed with official links but exam binaries are not mirrored. The audit distinguishes cohort editions from newer editions and records remaining official-source verification work.


## General textbook official-page discovery

Official landing pages have now been identified for the ten general textbooks in the 1406 mathematics-track academic-record scope. Nine direct PDF attachment URLs and cohort printings remain unverified; see the [official landing-page discovery report](docs/1406-general-textbook-official-page-discovery-2027-01-01.md) and [machine-readable catalog](catalog/1406-general-textbook-official-page-discovery-2027-01-01.json). The discovery does not authorize mirroring; each binary still requires independent edition, integrity, privacy, and rights checks.


## Official PDF acquisition — general textbooks

Eight of the ten general textbooks now have verified official Growth PDF attachment URLs, cover-page book-code/grade checks, 1405 printing statements, page counts and SHA-256 fingerprints. The files remain in personal staging and are **not mirrored** because their printed rights notices require permission. Grade 11 Arabic 2 (111206) was subsequently acquired from the official generic Grade 11 Arabic 2 page; its printed rights notice requires permission before public mirroring. See the [acquisition audit](docs/1406-general-textbook-official-pdf-acquisition-2027-01-01.md) and [machine-readable catalog](catalog/1406-general-textbook-official-page-discovery-2027-01-01.json).


## Acquisition status correction — ten general textbooks

**Current verified state (2027-01-01):** all ten general textbooks in the 1406 mathematics-track academic-record scope have now been acquired from official Growth pages and fingerprinted in personal staging. Their direct official PDF URLs, book codes, printing statements, byte counts, page counts, SHA-256 fingerprints, normalized-copy fingerprints where available, and rights states are recorded in the [general textbook acquisition register](catalog/1406-general-textbook-acquisition-status-2027-01-01.json). **None of these ten binaries is mirrored here**: the reviewed printed notices require rights-holder permission for reproduction and online publication. The earlier README paragraphs saying that these PDFs were not yet acquired or that direct URLs remained unverified are superseded by this register and the [status correction report](docs/1406-general-textbook-acquisition-status-correction-2027-01-01.md).

The correct Grade 11 Religion 2 book is code 111204 (tenth printing 1405); code 111205 is the Humanities variant and must not be used for the mathematics-track course. Preliminary contact-sheet review covers all ten titles; high-resolution follow-up remains pending for English 2 p.13, English 3 p.13 and Health and Hygiene p.160.
