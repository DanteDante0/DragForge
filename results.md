# DragShift macOS end-to-end — 15/17 passed

| # | Scenario | Result | Detail | Time |
|---|---|---|---|---|
| 1 | JPG → PNG | ✅ | D-Photo.png · 2400×1600 | 10.4s |
| 2 | JPG → WEBP | ✅ | D-Photo.webp · 2400×1600 | 9.6s |
| 3 | JPG → HEIC | ✅ | D-Photo.heic · 2400×1600 | 11.5s |
| 4 | JPG → PDF | ✅ | D-Photo.pdf · 1 page(s) | 9.1s |
| 5 | PNG → JPG | ✅ | D-Graphic.jpg · 800×533 | 9.6s |
| 6 | PDF → JPG (3 pages) | ❌ | AssertionError: no output file appeared | 22.6s |
| 7 | PDF → TXT | ✅ | D-Report.txt | 9.0s |
| 8 | DOCX → PDF | ✅ | D-Letter.pdf · 1 page(s) | 9.4s |
| 9 | PDF Split | ❌ | AssertionError: no output file appeared | 24.1s |
| 10 | PDF Rotate | ✅ | all pages at 90° | 9.7s |
| 11 | PDF Compress | ✅ | 224 KB → 106 KB | 10.5s |
| 12 | Merge 2 PDFs | ✅ | 5 pages | 12.5s |
| 13 | Compress (window, Enter) | ✅ | 354 KB → 112 KB | 12.2s |
| 14 | Resize 50% (window, Enter) | ✅ | 2400×1600 → 1200×800 | 12.3s |
| 15 | Add BG (window, Enter) | ✅ | 800×533 → 992×725 | 13.1s |
| 16 | Metadata: remove all (Enter) | ✅ | 0 metadata fields left | 12.4s |
| 17 | Slices filled before the mouse moves | ✅ | files read from the drag pasteboard | 0s |