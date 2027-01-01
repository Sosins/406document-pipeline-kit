# 406 Document Pipeline Kit

A public, source-first toolkit and catalog for educational document acquisition, validation, normalization, question-bank preparation, and reproducible document-processing workflows.

## Repository scope

This repository is intended for reusable tools, neutral schemas, public research, and a catalog of official educational-resource locations. It must not contain private study records, personal performance data, user-specific schedules, private repository content, credentials, or identifiable metadata.

## Official source catalog

The initial source registry is maintained in [catalog/official-sources.json](catalog/official-sources.json). The scoped [1406 mathematics-track resource register](catalog/1406-math-track-resource-register.json) lists the entrance-exam textbooks, academic-record subjects, and official exam-archive discovery targets. These catalogs record source locations and metadata.

- Iranian school textbooks: [chap.sch.ir](https://chap.sch.ir/) and [chap.oerp.ir](https://chap.oerp.ir/)
- National entrance examinations: [sanjesh.org](https://www.sanjesh.org/)
- National final examinations and correction guidance: [azmoon.medu.gov.ir](https://azmoon.medu.gov.ir/)


## Acquisition workflow

1. Discover the resource on its official source.
2. Record its title, issuing body, academic year, subject, grade/field, exam session, source URL, and retrieval timestamp.
3. Verify that the downloaded file is the public, non-personalized edition.
4. Check document integrity, metadata, embedded files, annotations, forms, hidden text, OCR text, and images.
5. Record file size, MIME type, and SHA-256.
6. publish them all.

## Privacy boundary

Zero personal-data disclosure is mandatory. Do not add personal names, account identifiers, contact details, candidate numbers, barcodes, answer sheets tied to an individual, scores, study plans, progress records, private logs, secrets, or private-repository artifacts. Do not import private Git history.
 
