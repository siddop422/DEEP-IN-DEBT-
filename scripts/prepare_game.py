#!/usr/bin/env python3
"""Expand and prepare the single-file DEEP DEBT game for native wrappers."""
from pathlib import Path
import lzma
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source" / "deep_debt.html.xz"
WWW = ROOT / "www"
THREE_MODULE = ROOT / "node_modules" / "three" / "build" / "three.module.js"

def main():
    if not SOURCE.is_file():
        raise SystemExit(f"Missing source archive: {SOURCE}")
    if not THREE_MODULE.is_file():
        raise SystemExit(f"Missing Three.js module: {THREE_MODULE}")
    WWW.mkdir(parents=True, exist_ok=True)
    html = lzma.decompress(SOURCE.read_bytes()).decode("utf-8")
    external = "https://unpkg.com/three@0.160.0/build/three.module.js"
    if external not in html:
        raise SystemExit("Expected Three.js import-map URL was not found.")
    html = html.replace(external, "./vendor/three.module.js")
    if "DEEP DEBT" not in html:
        raise SystemExit("Game title rename did not apply.")
    (WWW / "index.html").write_text(html, encoding="utf-8", newline="\n")
    vendor = WWW / "vendor"
    vendor.mkdir(exist_ok=True)
    shutil.copy2(THREE_MODULE, vendor / "three.module.js")
    print(f"Prepared {WWW / 'index.html'} ({len(html):,} characters)")
    print("Three.js is bundled locally; the game does not need a CDN.")

if __name__ == "__main__":
    main()
