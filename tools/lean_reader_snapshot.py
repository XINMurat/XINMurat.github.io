#!/usr/bin/env python3
"""Copy the published selection of the Lean reader experiment into lean-reader/.

The records live outside this repository (rontgen-out/, next to a 74 GB index).
This script copies a fixed, reviewed selection, and for each file:

- adds front matter (layout: evidence, title from the first heading);
- keeps links to other selected files, rewritten from .md to .html;
- turns links to files outside the selection into plain text marked
  "(yayımlanmadı)", so no link points at an unpublished or private file;
- turns absolute local paths into repository-relative source paths;
- records the SHA-256 of the original and of the copy in lean-reader/HASHES.json.

Every file in SELECTION was read in full before it was added. Add a file only
after reading it the same way.

Usage:
    python tools/lean_reader_snapshot.py <path-to-rontgen-out>
"""
from __future__ import annotations

import hashlib
import json
import posixpath
import re
import sys
from pathlib import Path

SELECTION = [
    # round 1 and the method
    "okuyucu-simulasyonu/YONTEM.md",
    "okuyucu-simulasyonu/SONUC.md",
    "okuyucu-simulasyonu/MAKALE-RONTGEN-OKUMASI.md",
    # rounds 2-9: results; articles of rounds 4 (last score change) and 9
    *[f"okuyucu-simulasyonu/tur{i}/SONUC-V{i}.md" for i in range(2, 10)],
    "okuyucu-simulasyonu/tur4/MAKALE-V4.md",
    "okuyucu-simulasyonu/tur9/MAKALE-V9.md",
    # six-task A/B reader experiment
    *[f"okuyucu-simulasyonu/alti-gorev-v1/{n}.md" for n in
      ("PROTOKOL", "GOREVLER", "A-CEVAPLAR", "B-CEVAPLAR", "KARSILASTIRMA", "SONUC", "MAKALE")],
    # ten-step plan
    "okuyucu-simulasyonu/yol-plani/OKUMA-YOLU.md",
    *[f"okuyucu-simulasyonu/yol-plani/{n}.md" for n in
      ("P01-KAYNAK-IZI", "P01-UST-BAGLANTI", "P01-KAPANIS", "P02-GAIN-TAU-GIRDILERI", "P03-LW-NORMALIZASYON",
       "P04-YARDIMCI-ASAL-CISIM", "P05-GEOMETRI-KARAKTER-KARTLARI", "P06-ANALITIK-ALTYAPI", "P07-USS-400")],
    # P09 reader and P10 article
    *[f"okuyucu-simulasyonu/p09-okuma-yolu-v1/{n}.md" for n in
      ("PROTOKOL", "GOREVLER", "OLCUTLER", "CEVAPLAR", "DEGERLENDIRME", "SONUC")],
    *[f"okuyucu-simulasyonu/p10-makale-v1/{n}.md" for n in
      ("MAKALE-P10", "SONUC", "KARSILASTIRMA-TAMND", "KARSILASTIRMA-MIT", "KARSILASTIRMA-XINMURAT")],
    # glossary used by the reading route
    "lean-export/SOZLUK.md",
    # source audit of idea 5 and Q5 (2026-12-01)
    "moduller/rehber-iddia-denetimi.md",
    # reading guides and their reader rounds (2026-12-01)
    "rehber/UZUN-REHBER.md", "rehber/LONG-GUIDE.en.md",
    *[f"okuyucu-simulasyonu/rehber-v{v}/{n}.md" for v in (1, 2) for n in ("PROTOKOL", "SONUC")],
]

OUT = Path(__file__).resolve().parents[1] / "lean-reader"
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
LOCAL = re.compile(r"[A-Za-z]:[/\\]TRAE[/\\]riemann-lean[/\\]")


def title_of(text: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", text, re.M)
    return (m.group(1).strip() if m else fallback).replace('"', "'")


def rewrite(text: str, src: str, selected: set[str]) -> str:
    here = posixpath.dirname(src)

    def fix(m: re.Match) -> str:
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        if LOCAL.match(target):
            rel = LOCAL.sub("", target).replace("\\", "/")
            return f"{label} (`{rel}`)"
        path, _, anchor = target.partition("#")
        resolved = posixpath.normpath(posixpath.join(here, path))
        if resolved in selected:
            new = posixpath.relpath(resolved, here)
            new = new[:-3] + ".html" if new.endswith(".md") else new
            return f"[{label}]({new}{'#' + anchor if anchor else ''})"
        return f"{label} *(yayımlanmadı)*"

    text = LINK.sub(fix, text)
    return LOCAL.sub("", text)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    root = Path(sys.argv[1])
    selected = set(SELECTION)
    hashes = {}
    for src in SELECTION:
        raw = (root / src).read_bytes()
        text = raw.decode("utf-8")
        body = rewrite(text, src, selected)
        page = f'---\nlayout: evidence\ntitle: "{title_of(text, src)}"\nlang: {'en' if str(src).endswith('.en.md') else 'tr'}\n---\n\n{body}'
        dest = OUT / src
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8", newline="\n")
        hashes[src] = {"original_sha256": hashlib.sha256(raw).hexdigest(),
                       "copy_sha256": hashlib.sha256(page.encode("utf-8")).hexdigest()}
    (OUT / "HASHES.json").write_text(json.dumps(hashes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(hashes)} dosya kopyalandı: {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
