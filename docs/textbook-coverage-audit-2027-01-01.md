# Textbook coverage audit — 2027-01-01

## Purpose

Identify gaps between the 1406 mathematics-track textbook set and the files already mirrored in this public repository. This audit is a publication-planning record; it does not claim that unacquired files have been published.

## Public-repository baseline

- The repository tree contains 14 textbook PDF mirrors in total.
- Five are the 1405–1406 grade-12 mathematics-track core books, already described in `manifests/textbooks/textbooks-1405-1406-grade-12.json`.
- Additional older cohort editions are present under 1403–1404 and 1404–1405. They must not be treated as substitutes for a 1405–1406 edition without a curriculum/edition check.
- The repository's current acquisition policy requires independent acquisition from the issuing authority; it does not permit copying private-repository files or history into this public repository.

## Newly identified coverage candidates

The following 16 textbook records were identified during a separate textbook inventory. Their exact current-edition status and official download URL must be confirmed from the issuing authority before mirroring. Page counts below describe the inspected candidate files, not a claim that the public edition has been verified.

| Grade | Book code | Title | Pages | Public binary status |
|---:|---:|---|---:|---|
| 11 | 111201 | فارسی (۲) | 168 | Not mirrored; official edition/source verification pending |
| 11 | 111206 | عربی (۲) | 112 | Not mirrored; official edition/source verification pending |
| 11 | 111209 | فیزیک (۲) | 144 | Existing older-edition mirror must not be assumed equivalent |
| 11 | 111213 | هندسه (۲) | 80 | Existing older-edition mirror must not be assumed equivalent |
| 11 | 111230 | انگلیسی (۲) | 112 | Not mirrored; official edition/source verification pending |
| 12 | 112201 | فارسی (۳) | 184 | Not mirrored; official edition/source verification pending |
| 12 | 112206 | عربی (۳) | 80 | Not mirrored; official edition/source verification pending |
| 12 | 112204 | دین و زندگی (۳) | 144 | Not mirrored; official edition/source verification pending |
| 12 | 112230 | انگلیسی (۳) | 104 | Not mirrored; official edition/source verification pending |
| 12 | 112268 | سلامت | 192 | Not mirrored; official edition/source verification pending |
| 12 | 112220 | هویت اجتماعی | 104 | Not mirrored; official edition/source verification pending |
| 12 | 112214 | حسابان (۲) | 152 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |
| 12 | 112213 | هندسه (۳) | 88 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |
| 12 | 112215 | ریاضیات گسسته | 94 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |
| 12 | 112209 | فیزیک (۳) رشته ریاضی | 176 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |
| 12 | 112210 | شیمی (۳) | 136 | Already mirrored in the 1405–1406 grade-12 manifest; verify exact repository path/hash there |

## Critical track mismatch: grade-11 Religion 2

- The inspected archive `دینی ۲.tar.xz` contains a PDF with book code **111205**, identified on its cover as the humanities-track edition.
- It is not the mathematics/physics-track book and must not be used for the 1406 mathematics-track syllabus.
- The target book is **دین و زندگی (۲), code 111204**. The official Growth portal has a page specifically for mathematics/physics, experimental sciences, technical/vocational and work/knowledge tracks: https://www.roshd.ir/11/دین-و-زندگی-2-پایه-یازدهم
- A secondary-hosted PDF search result displays code 111204 and a 1405 printing, but it is not an issuing-authority download. It is not treated as an acquired official source.
- The official textbook portal could not be retrieved through the tested secure client path. TLS verification was not bypassed. Do not publish a secondary copy as though it came from the official portal.

## Publication gate and next work

1. Resolve official access to the textbook portal using a normal, certificate-valid route.
2. Independently download each missing current-edition textbook from the issuing authority into the public publication pipeline; do not copy binaries from the private project repository.
3. Confirm academic year, track, book code, title page, page count, SHA-256, PDF integrity, privacy/embedded content and visual rendering.
4. Add verified files and their detailed provenance to the public textbook manifest.
5. Keep older editions clearly versioned; never silently replace them.
6. Keep all personal study data, learner performance, schedules and private logs outside this public repository.

## Sources

- Official textbook portal: https://chap.sch.ir/
- Official Growth page for the correct grade-11 Religion 2 track: https://www.roshd.ir/11/دین-و-زندگی-2-پایه-یازدهم
- Public repository's existing 1405–1406 grade-12 manifest: `manifests/textbooks/textbooks-1405-1406-grade-12.json`
- Public repository's publication policy: `docs/acquisition-and-publication-policy.md`
