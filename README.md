# DragForge

A custom macOS build combining **[DragShift](https://github.com/llamaboi55/DragShift)** (Shift+drag liquid-glass radial file menu) with **[FolderForge](https://github.com/KeplSiv/FolderForge)** (native macOS folder icon designer), plus audio conversion, `.icns` conversion, and cleaner multi-file output handling.

![DragShift Preview](docs/preview.png)

## What's New in DragForge

Built on top of upstream DragShift, this fork adds:

* **Audio Conversion (via `ffmpeg`):** Convert `.m4a`, `.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.opus`, `.aiff`, `.aif`, `.wma`, and `.alac` files to `MP3`, `WAV`, `M4A`, `FLAC`, `OGG`, `OPUS`, `AAC`, and `AIFF`. Automatically searches `PATH`, `/opt/homebrew/bin/ffmpeg`, and `/usr/local/bin/ffmpeg`.
* **`.icns` Image Support:** Drag Apple `.icns` icon files straight into the radial menu to convert them to `PNG`, `JPG`, `WEBP`, `HEIC`, `TIFF`, `AVIF`, `BMP`, `PDF`, `ICO`, or `GIF` (and edit them with DragShift's image tools).
* **Subfolder Output for Multi-File PDFs:**
  * **PDF Split** saves pages into a `<filename> Split/` subfolder instead of cluttering the source folder.
  * **Multi-page PDF → JPG / PNG** saves pages into `<filename> JPG/` or `<filename> PNG/`.
  * Single-page PDFs still save next to the original; Toast **Undo** cleans up empty folders.
* **No Continuous Hub-Hover Flipping:** Disabled the automatic 420 ms hub-hover ring flip so the menu stays put until you press **Shift** (or **Tab** / click the hub in click mode).
* **FolderForge Integration (Folders):** Shift+drag any folder (excluding `.app` bundles) to style it with **actual rendered folder preview thumbnails** on the radial wheel:
  * **Primary Wheel (`Style` — 8 slices):** **Custom…** (top, opens FolderForge with the folder loaded), **Code**, **Photos**, **Music**, **Reset** (bottom, restores the original icon), **Video**, **Documents**, **Work**.
  * **Secondary Wheel (`Themes` — 8 slices):** Full-bleed scenery image-filled FolderForge styles with matching colored inner paper strips — **Nebula**, **Forest**, **Aurora**, **Sunset**, **Ocean**, **Desert**, **Sakura**, and **Alpine**.

## Requirements (macOS)

* macOS 14+ (tested on Apple Silicon / M2)
* Python 3.12+ (or 3.13)
* `ffmpeg` for audio conversion (`brew install ffmpeg`)
* Xcode Command Line Tools (`xcode-select --install`) if compiling `FolderForge.app` from source

## Build from Source

### 1. Set up Python environment & run tests

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/pip install -r requirements.txt pyinstaller pytest
QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q
```

### 2. Build `FolderForge.app` (optional, for folder styling)

```bash
git clone https://github.com/KeplSiv/FolderForge.git ../FolderForge
cd ../FolderForge
./build.sh
cd -
```

### 3. Build `DragShift.app`

```bash
.venv/bin/pyinstaller DragShift.spec --noconfirm
# Embed FolderForge.app inside the bundle:
ditto ../FolderForge/dist/FolderForge.app dist/DragShift.app/Contents/Resources/FolderForge.app
# Smoke test:
QT_QPA_PLATFORM=offscreen dist/DragShift.app/Contents/MacOS/DragShift --selftest
```

### 4. Install to `/Applications`

```bash
rm -rf /Applications/DragShift.app
ditto dist/DragShift.app /Applications/DragShift.app
open /Applications/DragShift.app
```

> **Note on macOS Screen Recording permission:** Locally rebuilt ad-hoc signed binaries get a new code-signing hash on each build. If macOS re-prompts for Screen Recording after a rebuild, remove the old entry in **System Settings → Privacy & Security → Screen Recording** and re-grant access to the current `/Applications/DragShift.app` (or sign builds with a persistent local certificate).

## Credits & License

DragForge is built on two MIT-licensed open-source projects:

* **[DragShift](https://github.com/llamaboi55/DragShift)** — MIT License (`LICENSE`)
* **[FolderForge](https://github.com/KeplSiv/FolderForge)** — MIT License (`THIRD_PARTY_NOTICES.md`)

All credits for the core radial menu, liquid-glass renderer, file tools, and native folder icon engine go to their respective authors.
