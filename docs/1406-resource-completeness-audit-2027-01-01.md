# 1406 resource completeness audit — 2027-01-01

## Scope and interpretation

This audit checks the public repository against the project's current 1406 Mathematics and Technical Sciences resource register. It distinguishes:
- cohort-correct textbooks from newer editions;
- public PDF binaries from metadata-only records;
- official-source acquisition from a source URL merely being listed;
- entrance-exam archives from final-exam archives.

A repository being described as "for personal use" does not make a GitHub repository private. A public repository is accessible to other people and may be indexed, cloned, forked or cached. The user's plan to delete it after the exam does not change its present visibility. This audit therefore does not add third-party PDFs whose own rights notice requires permission. The goal of reducing ChatGPT action usage can be served by storing source metadata, manifests, checksums and permitted materials in the repository, without exposing restricted binaries.

## Current public textbook inventory

There are 14 public textbook PDFs:
- Grade 10, academic year 1403–1404: four specialized books (Math 1, Geometry 1, Physics 1, Chemistry 1).
- Grade 11, academic year 1404–1405: five specialized books (Calculus 1, Geometry 2, Statistics and Probability, Physics 2, Chemistry 2).
- Grade 12, academic year 1405–1406: five specialized books (Calculus 2, Geometry 3, Discrete Mathematics, Physics 3, Chemistry 3).

The nine grade-10/11 books are cohort-aligned for the 1406 entrance-exam cycle. The five grade-12 books are from 1405–1406. Existing manifests contain SHA-256 values, page counts, normalized PDF checks and automated privacy checks; complete page-by-page visual review is still pending for the cohort files.

## Cohort textbook gaps

The current textbook manifests cover only the specialized STEM public PDFs. All ten general academic-record textbooks have since been independently acquired from official Growth pages and fingerprinted in personal staging; none is mirrored publicly because rights-holder permission is required. The authoritative acquisition details are in `catalog/1406-general-textbook-acquisition-status-2027-01-01.json`.

| Grade | Book code | Title | Public PDF status | Notes |
|---:|---:|---|---|---|
| 11 | 111201 | فارسی ۲ | Acquired in personal staging; not mirrored | Rights-holder permission required |
| 11 | 111206 | عربی، زبان قرآن ۲ | Acquired in personal staging; not mirrored | Rights-holder permission required |
| 11 | 111204 | دین و زندگی ۲ | Acquired in personal staging; not mirrored | Correct shared-track book; rights notice requires permission for online reproduction |
| 11 | 111230 | انگلیسی ۲ | Acquired in personal staging; not mirrored | Rights-holder permission required |
| 12 | 112201 | فارسی ۳ | Acquired in personal staging; not mirrored | Rights-holder permission required |
| 12 | 112206 | عربی، زبان قرآن ۳ | Acquired in personal staging; not mirrored | Rights-holder permission required |
| 12 | 112204 | دین و زندگی ۳ | Acquired in personal staging; not mirrored | Rights-holder permission required |
| 12 | 112230 | انگلیسی ۳ | Acquired in personal staging; not mirrored | Rights-holder permission required |
| 12 | 112268 | سلامت و بهداشت | Acquired in personal staging; not mirrored | Rights-holder permission required |
| 12 | 112220 | علوم اجتماعی / هویت اجتماعی | Acquired in personal staging; not mirrored | Official title/code and edition recorded in acquisition register |

The grade-11 Religion 2 copy is code 111204, tenth printing 1405, 160 pages, 19,331,131 bytes, SHA-256 `77d162328373f92f31fc3cb335685d075372259debd4a52bbca8d7c9ffa36641`. Its page-4 notice says reproduction, electronic use and online presentation require permission from the Organization for Educational Research and Planning. The file remains in temporary staging and is not a public mirror.

## Newer 1405–1406 specialized textbook editions

A separate source-discovery catalog lists 14 specialized textbooks for the current academic year. Five grade-12 binaries are already mirrored. Nine other title-level records have direct HTTP URLs and HEAD metadata only; the bytes have not been downloaded or hash-verified:
- Grade 10: 110211 Math 1; 110213 Geometry 1; 110209 Physics 1; 110210 Chemistry 1.
- Grade 11: 111214 Calculus 1; 111213 Geometry 2; 111215 Statistics and Probability; 111209 Physics 2; 111210 Chemistry 2.

These 1405–1406 editions must not replace the 1406 cohort's 1403–1404 grade-10 and 1404–1405 grade-11 editions without an explicit syllabus/version decision. They are useful as current references, not automatically cohort-correct sources.

## Examination archives

The public exam discovery catalog contains 141 records across 1402–1405:
- 21 entrance-exam records (question booklets and answer-key/official portal entries).
- 120 final-exam records (questions, scoring guides, listening audio/transcripts).
- 138 PDF records and 2 audio records, with transcript records represented separately in metadata.

These are metadata and official-link records only. The current manifests include:
- Entrance exam manifest: 21 records across 1402–1405; no exam PDF binaries mirrored.
- Final exams Khordad 1403–1404: 82 records; metadata/official links only.
- Final exams Tir 1405: 38 records; metadata/official links only.

The manifests intentionally do not duplicate restricted exam PDFs. Their rights status is not established. Some source pages are identified but their individual attachment URLs still require direct official-page verification. The 1404 second-session discovery remains secondary-only where no official Sanjesh attachment was identified.

## Outstanding source and validation work

1. Obtain rights-holder permission for the ten acquired general textbooks before any public binary mirroring; their official URLs, editions, page counts and fingerprints are recorded in the acquisition register.
2. Obtain a certificate-valid official download route for chap.sch.ir / chap.oerp.ir. Do not disable TLS verification. Previously recorded HTTP links are discovery leads, not secure authenticated downloads.
3. For each permitted file, record original SHA-256, page count, qpdf diagnostics, extracted-text fingerprint, privacy checks and visual review before adding a public binary.
4. Verify official Sanjesh attachment links for all 1402–1405 entrance-exam sessions, including final answer keys and missing second sessions.
5. Verify subject-level attachment links on the Ministry final-exam portal for each grade/session; the 1405 manifests have 38 records for Tir, but other sessions/rounds may be missing.
6. Complete manual visual review for the existing cohort PDFs and all newly acquired resources.
7. Reconcile the final 1406 official syllabus and academic-record regulations before treating the resource register as exhaustive.

## Source files inspected

- `catalog/1406-math-track-resource-register.json`
- `catalog/textbook-cohort-1406-grade10-grade11-source-discovery.json`
- `catalog/textbook-source-discovery-1405-1406.json`
- `catalog/exam-archive-discovery-2027-01-01.json`
- `manifests/textbooks/cohort-1406-grade10-grade11.json`
- `manifests/textbooks/textbooks-1405-1406-grade-12.json`
- Entrance-exam and final-exam manifests under `manifests/`

## Status

The public repository is not yet a complete 1406 resource library. Its specialized STEM textbook core is present (14 PDFs); all ten general academic-record textbooks have been acquired and fingerprinted in personal staging but are not mirrored (0/10) because rights-holder permission is required; exam archives are indexed but not mirrored; current-year non-cohort editions have discovery metadata but are not fully acquired and validated. The ten general titles are therefore no longer acquisition gaps; they remain publication-blocked.


## Acquisition-status correction (2027-01-01)

The earlier table and status text are superseded where they described the ten general textbooks as missing, source-URL-pending or not yet acquired. All ten have since been acquired from official Growth pages and fingerprinted in personal staging. Their source URLs, edition statements, byte counts, page counts and SHA-256 values are recorded in `catalog/1406-general-textbook-acquisition-status-2027-01-01.json`. **Public binary mirrors remain 0/10** because the printed rights notices require rights-holder permission. Preliminary contact-sheet review is complete; high-resolution review is complete for English 2 PDF page 13, English 3 PDF page 13 and Health and Hygiene PDF page 160; all three are confirmed blank separator pages, with Lesson 1 resuming on page 14 in both English books and Chapter 6 resuming on page 161 in Health and Hygiene.
