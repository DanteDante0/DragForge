"""Folder customization via bundled FolderForge (macOS)."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from .util import UserError

# Primary wheel: 6 FolderForge presets (with Custom… at top and Reset at bottom -> 8 slices).
FOLDER_PRESETS: list[tuple[str, str, str]] = [
    ("Code", "</>", "Blue coding folder"),
    ("Photos", "▣", "Orange photos folder"),
    ("Music", "♪", "Pink music folder"),
    ("Video", "▶", "Indigo video folder"),
    ("Documents", "▤", "Cyan documents folder"),
    ("Work", "◈", "Slate work folder"),
]

# Secondary wheel: 8 scenery image-filled FolderForge styles.
FOLDER_THEMES: list[tuple[str, str, str]] = [
    ("Nebula", "✦", "Cosmic purple nebula"),
    ("Forest", "♣", "Misty sunlit pine forest"),
    ("Aurora", "≈", "Northern lights & peaks"),
    ("Sunset", "☀", "Ocean sunset clouds"),
    ("Ocean", "◈", "Underwater turquoise rays"),
    ("Desert", "▲", "Golden twilight dunes"),
    ("Sakura", "✿", "Spring cherry blossoms"),
    ("Alpine", "△", "Dawn mountain mirror lake"),
]


def preset_icon_path(name: str) -> str:
    slug = name.lower().replace(" ", "-")
    p = Path(__file__).resolve().parent / "assets" / "folder_icons" / f"{slug}.png"
    return str(p) if p.is_file() else ""


def theme_style_path(name: str) -> Path | None:
    slug = name.lower().replace(" ", "-")
    p = Path(__file__).resolve().parent / "assets" / "folder_styles" / f"{slug}.json"
    return p if p.is_file() else None


def find_folderforge_app() -> Path | None:
    """Locate the bundled FolderForge.app, falling back to /Applications or dev build."""
    candidates: list[Path] = []
    if getattr(sys, "frozen", False):
        # DragShift.app/Contents/MacOS/DragShift -> DragShift.app/Contents/Resources/FolderForge.app
        candidates.append(Path(sys.executable).resolve().parent.parent / "Resources" / "FolderForge.app")
    candidates.append(Path("/Applications/FolderForge.app"))
    candidates.append(Path(__file__).resolve().parent.parent.parent / "vendor" / "FolderForge.app")
    candidates.append(Path("/Users/td/.gemini/antigravity/scratch/FolderForge/dist/FolderForge.app"))
    for app in candidates:
        exe = app / "Contents" / "MacOS" / "FolderForge"
        if exe.is_file():
            return app
    return None


def _run_cli(args: list[str]) -> None:
    app = find_folderforge_app()
    if app is None:
        raise UserError("FolderForge is not installed or bundled with this build.")
    exe = app / "Contents" / "MacOS" / "FolderForge"
    try:
        res = subprocess.run([str(exe), *args], capture_output=True, text=True)
    except OSError as e:
        raise UserError(f"Could not run FolderForge: {e}") from e
    if res.returncode != 0:
        msg = (res.stderr or res.stdout or "").strip().splitlines()
        raise UserError(msg[-1] if msg else "FolderForge failed.")


def apply_preset(paths: list[str], preset: str) -> list[Path]:
    outs: list[Path] = []
    style = theme_style_path(preset)
    for p in paths:
        if style is not None:
            _run_cli(["--apply", p, "--style", str(style)])
        else:
            _run_cli(["--apply", p, "--preset", preset])
        outs.append(Path(p))
    return outs


def reset_folders(paths: list[str]) -> list[Path]:
    outs: list[Path] = []
    for p in paths:
        _run_cli(["--reset", p])
        outs.append(Path(p))
    return outs


def open_custom(paths: list[str]) -> None:
    app = find_folderforge_app()
    if app is None:
        raise UserError("FolderForge is not installed or bundled with this build.")
    try:
        subprocess.Popen(["open", "-a", str(app), *paths])
    except OSError as e:
        raise UserError(f"Could not launch FolderForge: {e}") from e
