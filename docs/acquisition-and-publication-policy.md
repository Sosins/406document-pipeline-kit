# Independent Acquisition and Publication Policy

## 1. Purpose

Collect and index official educational resources without transferring files or history from private repositories. The public repository may contain reusable processing tools and neutral resource metadata.

## 2. Source hierarchy

Use the issuing authority's own portal as the primary source:

| Resource family | Official discovery portal |
|---|---|
| School textbooks | https://chap.sch.ir/ |
| Alternative textbook portal | https://chap.oerp.ir/ |
| National entrance examinations | https://www.sanjesh.org/ |
| National final examinations | https://azmoon.medu.gov.ir/ |

Third-party news pages may help discover that a new edition exists, but they are not substitutes for the issuing authority's file.

## 3. Required acquisition record

For every candidate resource, record:
- issuing authority and official page;
- exact title and resource type;
- academic/exam year and session;
- grade, field, and subject where applicable;
- edition, version, and publication date where available;
- official download URL and UTC retrieval time;
- original filename, MIME type, byte size, and SHA-256;
- redistribution permission basis and evidence;
- privacy and integrity review results.

Do not guess missing metadata. Mark it as unknown or leave it pending.

## 4. File-level safety review

Before a file is accepted:
- confirm that it is the intended public edition;
- reject individualized candidate documents and scans;
- inspect PDF metadata and document information dictionaries;
- inspect attachments, annotations, form fields, layers, object streams, hidden text, OCR text, and embedded images;
- check for names, candidate numbers, barcodes, contact details, account identifiers, and other personal data;
- verify page count, rendering, text extraction, and file integrity;
- calculate SHA-256 and compare duplicates.

A basic text or metadata scan is not a complete privacy review.

## 5. Publication gate

A resource file may be mirrored only when both conditions are satisfied:
1. documented permission covers redistribution in this public repository; and
2. the exact file passes privacy and integrity checks.

If permission is unclear, publish only neutral metadata and a link to the official portal. If privacy or integrity is uncertain, do not publish the file.

## 6. Separation of rights

The repository's software license does not license third-party educational content. Each textbook, examination paper, answer key, and correction guide must be assessed independently.

## 7. No private-to-public transfer

Never copy files, generated outputs, personal records, or Git history from the private project repository into this public repository. Public resources must be acquired independently from their official sources.