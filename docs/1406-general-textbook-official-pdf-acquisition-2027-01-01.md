# 1406 general textbooks — official PDF extraction and acquisition audit

Reviewed: 2027-01-01

## Outcome

Eight of the ten general textbooks now have direct official Growth PDF URLs extracted and tested. All eight returned HTTP 200 with `application/pdf`, were downloaded to temporary personal staging, and their first pages confirmed the expected code, title, grade and applicable field. The ninth outstanding title is Grade 11 Arabic 2 (111206): its official Growth page identifies the correct mathematics/physics and experimental-sciences track, but its article model contains an empty attachments array and no downloadable PDF attachment was found. The tenth outstanding title, Religion 2 (111204), had already been acquired in the prior operation.

## Verified acquisition metadata

| Code | Title | Grade | Print | Pages | Bytes | SHA-256 |
|---|---|---:|---|---:|---:|---|
| 111201 | فارسی ۲ | 11 | 10th, 1405 | 168 | 7,825,774 | `81eeedb66da7d35423c2dda096b6c9f9cd4a730cbc4c6bef50363057cefb143f` |
| 111230 | انگلیسی ۲ | 11 | 10th, 1405 | 112 | 12,781,323 | `218f4ff6867cfff1f592ecb09dde853cdc9d09fb8bb6ac099048dfedeb92cec4` |
| 112201 | فارسی ۳ | 12 | 9th, 1405 | 184 | 8,399,357 | `0cb3b79369c07de039945fcf8546cbab8809ee23a955fd3bd1739d362cc80753` |
| 112206 | عربی، زبان قرآن ۳ | 12 | 9th, 1405 | 80 | 6,059,457 | `cf3b1ea0a05950f89b4981865bea9c53f8bc4996ea18cca3a847f27e0c6bdee5` |
| 112204 | دین و زندگی ۳ | 12 | 9th, 1405 | 144 | 17,230,833 | `b2dced5aa6cb5e83a976f15e7c8f29f57540655c6954b3e65f61e2ca8294f6f2` |
| 112230 | انگلیسی ۳ | 12 | 9th, 1405 | 104 | 9,118,820 | `98c0aa573f7401ef4527a13c207ebe9fd303dfa47f5495e50a99e761e36e7705` |
| 112268 | سلامت و بهداشت | 12 | 9th, 1405 | 192 | 6,813,124 | `38fde97bbf4dacfef49b756ac567c0323107eff1ebb556a0d51c6eeb68122958` |
| 112220 | هویت اجتماعی | 12 | 9th, 1405 | 104 | 7,572,152 | `743a6ab6a27ac2ba0f8953139413ba52d0e8b87099bb3786195e64fc7312eab6` |

The SHA-256 fingerprints and exact direct download URLs are stored in the machine-readable catalog.

## Validation and rights

- All eight files begin with the PDF signature `%PDF-`; `pdfinfo` parsed page count and page dimensions.
- `qpdf --check` produced warning-level findings related to linearization hint tables and/or outline offsets. This is not a clean integrity pass; further validation or a clean source copy is required.
- The printed rights pages of the downloaded titles restrict reproduction/copying and use without permission. The files therefore remain in temporary personal staging and were **not** added to the public repository.
- No local staging file was copied to GitHub. The public catalog records official links and fingerprints only.

## Remaining gap

Grade 11 Arabic 2 (111206) is the only title in this group still lacking an acquired official PDF. The correct Growth article was fetched successfully; its embedded article model lists `attachments: []`, and the page contains no direct FileId. The catalog records this precisely rather than fabricating a download URL.

## Next steps

1. Find the authorized official PDF for 111206 and verify its cover, edition and rights.
2. Resolve or independently validate qpdf warnings, then perform visual review.
3. Obtain written rights-holder permission before any public binary mirror.
4. Check the eight acquired books' content/edition against the exact 1406 cohort before declaring full coverage.


## ممیزی فنی PDFها — ۲۰۲۷-۰۱-۰۱

هر ۱۰ PDF با `pdfinfo`، `qpdf --check` و `pdftotext -layout` بررسی شدند. از هر فایل یک نسخه جداگانه با `qpdf --linearize` ساخته شد؛ اصل فایل‌ها دست‌نخورده باقی ماند.

| کد | عنوان | صفحات | صفحات بدون متن قابل استخراج | نتیجه |
|---|---|---:|---|---|
| 111204 | دین و زندگی ۲ | 160 | - | Clean normalized copy |
| 111206 | عربی ۲ | 112 | - | Clean normalized copy |
| 111201 | فارسی ۲ | 168 | 64,96,116,138,156 | Clean normalized copy |
| 111230 | انگلیسی ۲ | 112 | 13 | Clean normalized copy |
| 112201 | فارسی ۳ | 184 | 24,46,60,84,100,104,120,150,166,180 | Clean normalized copy |
| 112204 | دین و زندگی ۳ | 144 | 9,21,33 | Clean normalized copy |
| 112206 | عربی ۳ | 80 | - | Clean normalized copy |
| 112220 | هویت اجتماعی | 104 | 8,104 | Clean normalized copy |
| 112230 | انگلیسی ۳ | 104 | 13,16 | Clean normalized copy |
| 112268 | سلامت و بهداشت | 192 | 160 | Clean normalized copy |

### نتایج
- هر ۱۰ فایل اصلی با pdfinfo قابل خواندن و بدون رمزگذاری بودند.
- استخراج متن هر ۱۰ فایل موفق بود.
- هر ۱۰ فایل اصلی qpdf exit 3 با هشدارهای linearization hint table و outline offset داشتند.
- هر ۱۰ نسخه نرمال‌شده qpdf exit 0 گرفتند؛ هیچ خطای syntax یا stream encoding گزارش نشد.
- متن استخراج‌شده از نسخه اصلی و نرمال‌شده در هر ۱۰ مورد دقیقاً یکسان بود.
- صفحات فاقد متن قابل استخراج الزاماً خالی یا خراب نیستند؛ ممکن است تصویری باشند و باید بصری بررسی شوند.
- نسخه‌های نرمال‌شده فقط در staging لپ‌تاپ هستند و به مخزن عمومی منتقل نشده‌اند.

### محدودیت
بازبینی بصری صفحه‌به‌صفحه هنوز انجام نشده است. جلد، شناسنامه، صفحه حقوقی، فهرست، صفحات فاقد متن قابل استخراج و نمونه‌هایی از صفحات داخلی باید به‌صورت تصویری بررسی شوند. عبور qpdf به‌تنهایی سلامت محتوای دیداری را تضمین نمی‌کند.
