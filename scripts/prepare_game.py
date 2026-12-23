#!/usr/bin/env python3
"""Expand and prepare the single-file DEEP DEBT game for native wrappers."""
from pathlib import Path
import base64
import lzma
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source" / "deep_debt.html.xz"
SOURCE_DIR = ROOT / "source"
WWW = ROOT / "www"
THREE_MODULE = ROOT / "node_modules" / "three" / "build" / "three.module.js"

def load_archive():
    if SOURCE.is_file():
        return SOURCE.read_bytes()
    parts = sorted(SOURCE_DIR.glob("deep_debt.html.xz.b64.part*"))
    if len(parts) != 11:
        raise SystemExit(f"Expected 11 compressed source chunks; found {len(parts)}")
    encoded = "".join(part.read_text(encoding="ascii").strip() for part in parts)
    return base64.b64decode(encoded, validate=True)

def main():
    if not THREE_MODULE.is_file():
        raise SystemExit(f"Missing Three.js module: {THREE_MODULE}")
    WWW.mkdir(parents=True, exist_ok=True)
    html = lzma.decompress(load_archive()).decode("utf-8")
    external = "https://unpkg.com/three@0.160.0/build/three.module.js"
    if external not in html:
        raise SystemExit("Expected Three.js import-map URL was not found.")
    html = html.replace(external, "./vendor/three.module.js")
    if "DEEP DEBT" not in html:
        raise SystemExit("Game title rename did not apply.")
    (WWW / "index.html").write_text(html, encoding="utf-8", newline="\\n")
    vendor = WWW / "vendor"
    vendor.mkdir(exist_ok=True)
    shutil.copy2(THREE_MODULE, vendor / "three.module.js")
    print(f"Prepared {WWW / 'index.html'} ({len(html):,} characters)")
    print("Three.js is bundled locally; the game does not need a CDN.")

if __name__ == "__main__":
    main()
