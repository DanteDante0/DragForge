# DragShift macOS end-to-end — 15/17 passed

| # | Scenario | Result | Detail | Time |
|---|---|---|---|---|
| 1 | JPG → PNG | ✅ | D-Photo.png · 2400×1600 | 10.6s |
| 2 | JPG → WEBP | ✅ | D-Photo.webp · 2400×1600 | 9.4s |
| 3 | JPG → HEIC | ✅ | D-Photo.heic · 2400×1600 | 10.5s |
| 4 | JPG → PDF | ✅ | D-Photo.pdf · 1 page(s) | 9.2s |
| 5 | PNG → JPG | ✅ | D-Graphic.jpg · 800×533 | 9.5s |
| 6 | PDF → JPG (3 pages) | ❌ | AssertionError: no output file appeared | 23.2s |
| 7 | PDF → TXT | ✅ | D-Report.txt | 9.6s |
| 8 | DOCX → PDF | ✅ | D-Letter.pdf · 1 page(s) | 8.9s |
| 9 | PDF Split | ❌ | AssertionError: no output file appeared | 24.8s |
| 10 | PDF Rotate | ✅ | all pages at 90° | 10.1s |
| 11 | PDF Compress | ✅ | 224 KB → 106 KB | 10.5s |
| 12 | Merge 2 PDFs | ✅ | 5 pages | 13.5s |
| 13 | Compress (window, Enter) | ✅ | 354 KB → 112 KB | 12.1s |
| 14 | Resize 50% (window, Enter) | ✅ | 2400×1600 → 1200×800 | 12.5s |
| 15 | Add BG (window, Enter) | ✅ | 800×533 → 992×725 | 13.3s |
| 16 | Metadata: remove all (Enter) | ✅ | 0 metadata fields left | 12.6s |
| 17 | Slices filled before the mouse moves | ✅ | files read from the drag pasteboard | 0s |