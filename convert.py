#!/usr/bin/env python3
"""HEIC → JPG konverter – helyi mappa kiválasztással (macOS)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HEIC_EXTENSIONS = {".heic", ".heif"}
JPEG_QUALITY = 90


def show_dialog(title: str, message: str) -> None:
    escaped = message.replace("\\", "\\\\").replace('"', '\\"')
    script = (
        f'display dialog "{escaped}" with title "{title}" '
        'buttons {"OK"} default button "OK"'
    )
    subprocess.run(["osascript", "-e", script], capture_output=True)


def pick_folder() -> Path | None:
    script = 'POSIX path of (choose folder with prompt "Válaszd ki a HEIC fájlok mappáját")'
    result = subprocess.run(
        ["osascript", "-e", script],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0 or not result.stdout.strip():
        return None
    return Path(result.stdout.strip())


def find_heic_files(folder: Path) -> list[Path]:
    return sorted(
        f
        for f in folder.iterdir()
        if f.is_file() and f.suffix.lower() in HEIC_EXTENSIONS
    )


def convert_heic_to_jpg(heic_path: Path, jpg_path: Path) -> None:
    subprocess.run(
        [
            "sips",
            "-s",
            "format",
            "jpeg",
            "-s",
            "formatOptions",
            str(JPEG_QUALITY),
            str(heic_path),
            "--out",
            str(jpg_path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )


def main() -> int:
    gui = not sys.stdout.isatty()

    if sys.platform != "darwin":
        msg = "Ez a program jelenleg csak macOS-en működik (sips)."
        if gui:
            show_dialog("HEIC2JPG", msg)
        else:
            print(msg)
        return 1

    folder = pick_folder()
    if folder is None:
        return 0

    if not folder.is_dir():
        msg = f"Érvénytelen mappa: {folder}"
        if gui:
            show_dialog("HEIC2JPG", msg)
        else:
            print(msg)
        return 1

    heic_files = find_heic_files(folder)
    if not heic_files:
        msg = f"Nem található HEIC/HEIF fájl itt:\n{folder}"
        if gui:
            show_dialog("HEIC2JPG", msg)
        else:
            print(msg)
        return 0

    ok = 0
    failed = 0

    if not gui:
        print(f"Konvertálás: {folder}\n")

    for heic in heic_files:
        jpg = heic.with_suffix(".jpg")
        try:
            convert_heic_to_jpg(heic, jpg)
            if not gui:
                print(f"  ✓ {heic.name} → {jpg.name}")
            ok += 1
        except subprocess.CalledProcessError as exc:
            err = (exc.stderr or exc.stdout or str(exc)).strip()
            if not gui:
                print(f"  ✗ {heic.name}: {err}")
            failed += 1

    summary = f"Kész: {ok} sikeres, {failed} sikertelen.\n\n{folder}"
    if gui:
        show_dialog("HEIC2JPG", summary)
    else:
        print(f"\n{summary}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
