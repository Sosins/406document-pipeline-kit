# Textbook coverage audit — 2027-01-01

## Purpose

Identify gaps between the 1406 mathematics-track textbook set and the files already mirrored in this public repository. This audit is a publication-planning record; it does not claim that unacquired files have been published.

## Public-repository baseline

- The repository tree contains 14 textbook PDF mirrors in total.
- Five are the 1405–1406 grade-12 mathematics-track core books, already described in `manifests/textbooks/textbooks-1405-1406-grade-12.json`.
- Additional older cohort editions are present under 1403–1404 and 1404–1405. They must not be treated as substitutes for a 1405–1406 edition without a curriculum/edition check.
- The repository's current acquisition policy requires independent acquisition from the issuing authority; it does not permit copying private-repository files or history into this public repository.

## Newly identified coverage candidates

The following 16 textbook records were identified during a separate textbook inventory. The ten general titles in this table have since been acquired from official Growth pages and fingerprinted in personal staging. Their exact source URLs, printing statements, byte counts, page counts and SHA-256 values are in `catalog/1406-general-textbook-acquisition-status-2027-01-01.json`. None is mirrored publicly because rights-holder permission is required. Page counts below describe the inspected candidate files.

| Grade | Book code | Title | Pages | Public binary status |
|---:|---:|---|---:|---|
| 11 | 111201 | فارسی (۲) | 168 | Acquired and fingerprinted in personal staging; not mirrored pending rights permission |
| 11 | 111206 | عربی (۲) | 112 | Acquired and fingerprinted in personal staging; not mirrored pending rights permission |
| 11 | 111209 | فیزیک (۲) | 144 | Older edition observed; current cohort edition not yet officially acquired/verified |
| 11 | 111213 | هندسه (۲) | 80 | Existing older-edition mirror must not be assumed equivalent |
| 11 | 111230 | انگلیسی (۲) | 112 | Acquired and fingerprinted in personal staging; not mirrored pending rights permission |
| 12 | 112201 | فارسی (۳) | 184 | Acquired and fingerprinted in personal staging; not mirrored pending rights permission |
| 12 | 112206 | عربی (۳) | 80 | Acquired and fingerprinted in personal staging; not mirrored pending rights permission |
| 12 | 112204 | دین و زندگی (۳) | 144 | Acquired and fingerprinted in personal staging; not mirrored pending rights permission |
| 12 | 112230 | انگلیسی (۳) | 104 | Acquired and fingerprinted in personal staging; not mirrored pending rights permission |
| 12 | 112268 | سلامت | 192 | Acquired and fingerprinted in personal staging; not mirrored pending rights permission |
| 12 | 112220 | هویت اجتماعی | 104 | Acquired and fingerprinted in personal staging; not mirrored pending rights permission |
| 12 | 112214 | حسابان (۲) | 152 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |
| 12 | 112213 | هندسه (۳) | 88 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |
| 12 | 112215 | ریاضیات گسسته | 94 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |
| 12 | 112209 | فیزیک (۳) رشته ریاضی | 176 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |
| 12 | 112210 | شیمی (۳) | 136 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |

## Critical track mismatch: grade-11 Religion 2

- The inspected archive `دینی ۲.tar.xz` contains a PDF with book code **111205**, identified on its cover as the humanities-track edition.
- It is not the mathematics/physics-track book and must not be used for the 1406 mathematics-track syllabus.
- The target book is **دین و زندگی (۲), code 111204**. The official Growth portal has a page specifically for mathematics/physics, experimental sciences, technical/vocational and work/knowledge tracks: https://www.roshd.ir/11/دین-و-زندگی-2-پایه-یازدهم
- The correct PDF was subsequently downloaded directly from the official Growth page's HTTPS download endpoint. It is 19,331,131 bytes, 160 pages, SHA-256 `77d162328373f92f31fc3cb335685d075372259debd4a52bbca8d7c9ffa36641`; title page confirms code 111204 and tenth printing 1405.
- **Publication is blocked by the book's own rights notice.** Page 4 states that material and moral rights belong to the Organization for Educational Research and Planning and that printing/electronic use, presentation on virtual platforms, copying and other uses are prohibited without permission from that organization. The maintainer's general approval is not a substitute for the rights-holder's permission. The PDF remains in a temporary acquisition staging area and is not mirrored publicly.
- PDF integrity check returned qpdf exit 3 with linearization/hint-table/outline-offset warnings; no syntax/stream-encoding failure was reported. `pdfdetach` found zero embedded files; qpdf JSON shows an AcroForm dictionary with an empty fields array. Visual page-by-page review remains pending.
- The official source link and acquisition fingerprint are recorded here for traceability. TLS verification was not bypassed.

## Official acquisition record — Religion 2 code 111204

- Official Growth page: https://www.roshd.ir/11/دین-و-زندگی-2-پایه-یازدهم
- Download endpoint (official Growth host): https://www.roshd.ir/DesktopModules/Barrizon/LArticle/api/File/Get/b37ab10c-1671-447b-91c7-e7a52f4c3372?download=true
- Verified title-page identity: grade 11, Mathematics/Physics, Experimental Sciences, Technical/Vocational and Work/Knowledge tracks; book code 111204; tenth printing 1405.
- File fingerprint: 19,331,131 bytes; 160 pages; SHA-256 `77d162328373f92f31fc3cb335685d075372259debd4a52bbca8d7c9ffa36641`.
- Rights status: `rights_holder_permission_required`; not eligible for public binary mirroring until permission is obtained.

## Publication gate and next work

1. Obtain explicit rights-holder permission for the ten acquired general textbooks before considering public binary mirroring.
2. For the two unresolved grade-11 specialized titles (Physics 2 code 111209 and Geometry 2 code 111213), independently acquire and verify the current cohort editions from the issuing authority; do not copy binaries from the private project repository.
3. Confirm academic year, track, book code, title page, page count, SHA-256, PDF integrity, privacy/embedded content and visual rendering.
4. Add verified files and their detailed provenance to the public textbook manifest.
5. Keep older editions clearly versioned; never silently replace them.
6. Keep all personal study data, learner performance, schedules and private logs outside this public repository.

## Sources

- Official textbook portal: https://chap.sch.ir/
- Official Growth page for the correct grade-11 Religion 2 track: https://www.roshd.ir/11/دین-و-زندگی-2-پایه-یازدهم
- Public repository's existing 1405–1406 grade-12 manifest: `manifests/textbooks/textbooks-1405-1406-grade-12.json`
- Public repository's publication policy: `docs/acquisition-and-publication-policy.md`


## Acquisition-status correction (2027-01-01)

This audit's earlier discovery wording is superseded by `catalog/1406-general-textbook-acquisition-status-2027-01-01.json`: all ten general textbooks in scope have been acquired and fingerprinted from official Growth pages and are in personal staging. The public repository contains none of those ten binaries. The publication block is rights-based, not an acquisition or URL-discovery gap. High-resolution review is complete: English 2 PDF p.13 and English 3 PDF p.13 are blank separator pages before Lesson 1 on p.14; Health and Hygiene PDF p.160 is a blank separator before Chapter 6 on p.161. Poppler and Ghostscript agree; no content defect was observed.
