#!/usr/bin/env python3
"""Copy the published selection of the shortened-proof reading path into lean-reader/kisa/.

Sibling of tools/lean_reader_snapshot.py, for the second path: the reading of
lsernau/grh-lean (the shortened proof) and the documents that compare it with
the original. Two local roots feed it:

- <grh-lean>/rontgen-out/       -> lean-reader/kisa/<same path>
- <lean-karsilastirma>/         -> lean-reader/kisa/karsilastirma/<file>

For each file it adds front matter (layout: evidence), keeps links to other
selected files (.md -> .html), marks links outside the selection
"(yayımlanmadı)", turns absolute local paths into plain repository names, and
records the SHA-256 of the original and of the copy in lean-reader/kisa/HASHES.json.

Every file in the selection was read in full before it was added.

Usage:
    python tools/lean_short_snapshot.py <grh-lean/rontgen-out> <lean-karsilastirma>
"""
from __future__ import annotations

import hashlib
import json
import posixpath
import re
import sys
from pathlib import Path

SHORT = [
    "okuma-sirasi.md",
    *[f"moduller/{n}.md" for n in (
        "tur-1-ana-esitsizlik", "tur-2-galois-ve-literatur", "tur-3-bukmeler-ve-a-teoremi",
        "tur-4-b-teoremi-ikinci-moment", "tur-5-ikinci-momentin-hesabi", "tur-6-olcut-cisim-theta-geometri")],
    "moduller/yarim-uss-turetimi.md",
    *[f"matematik/{n}.md" for n in ("MATEMATIK-METNI", "GERI-KONTROL", "TESTLER-CIKTI", "SONUC")],
    *[f"matematik/tahmin-v1/{n}.md" for n in ("PROTOKOL", "GOREVLER", "ANAHTAR", "CEVAPLAR-A", "CEVAPLAR-B", "PUANLAMA", "SONUC")],
    # tahmin-v2: EK-KAYNAK.md is a verbatim Lean copy and stays local (licence)
    *[f"matematik/tahmin-v2/{n}.md" for n in ("PROTOKOL", "GOREVLER", "ANAHTAR", "CEVAPLAR-A", "CEVAPLAR-B", "PUANLAMA", "SONUC")],
    *[f"matematik/acik-uclu-v1/{n}.md" for n in ("PROTOKOL", "GOREVLER", "OLCUTLER", "OLCUTLER-ACIK", "CIFT-PROTOKOL", "ESLEME",
        "CEVAPLAR-X", "CEVAPLAR-Y", "CEVAPLAR-Z", "PUANLAMA", "PUANLAMA-ACIK-P1", "PUANLAMA-ACIK-P2", "CIFT-P1", "CIFT-P2", "SONUC")],
    # metin-karsilastirma-v1: HAM-ONERMELER.md is a verbatim Lean copy and stays local (licence)
    *[f"matematik/metin-karsilastirma-v1/{n}.md" for n in ("PROTOKOL", "PROTOKOL-2", "GOREVLER", "ESLEME", "ESLEME-2", "MATEMATIK",
        "REHBER", "BIRLESIK", "CEVAPLAR-K", "CEVAPLAR-L", "CEVAPLAR-M", "CEVAPLAR-N", "CIFT-P1", "CIFT-P2", "BIRLESIK-P1",
        "BIRLESIK-P2", "SONUC")],
    *[f"matematik/ogeler/{n}.md" for n in ("OGELER", "ESLESTIRME", "ESLESTIRME-v3", "MATEMATIK-METNI-v2", "SONUC")],
    *[f"matematik/ispatlar/{n}.md" for n in ("ISPAT-METNI", "LEAN-ADIMLARI", "ADIM-KAPSAMI", "ADIM-DENETIMI", "SONUC")],
    *[f"matematik/ispatlar/ana-esitsizlik/{n}.md" for n in ("ISPAT-METNI", "LEAN-ADIMLARI", "ADIM-KAPSAMI", "ADIM-DENETIMI", "SONUC")],
    *[f"matematik/ispatlar/teorem-c/{n}.md" for n in ("ISPAT-METNI", "LEAN-ADIMLARI", "ADIM-KAPSAMI", "ADIM-DENETIMI", "SONUC")],
    *[f"matematik/ispatlar/galois-bukmeler/{n}.md" for n in ("ISPAT-METNI", "LEAN-ADIMLARI", "ADIM-KAPSAMI", "ADIM-DENETIMI", "SONUC")],
    # galois-bukmeler/v2: TANIMLAR.md is a verbatim Lean copy and stays local (licence)
    *[f"matematik/ispatlar/galois-bukmeler/v2/{n}.md" for n in ("ISPAT-METNI", "ADIM-KAPSAMI", "SONUC")],
    # galois-bukmeler/v3: BAGLAM-PAKETI.md is a verbatim Lean copy and stays local (licence)
    *[f"matematik/ispatlar/galois-bukmeler/v3/{n}.md" for n in ("ISPAT-METNI", "ADIM-KAPSAMI", "SONUC")],
    *[f"okuyucu-v{v}/{n}.md" for v in (1, 2) for n in ("PROTOKOL", "GOREVLER", "OLCUTLER", "CEVAPLAR", "SONUC")],
    "rehber/KISA-REHBER.md", "rehber/SHORT-GUIDE.en.md",
    *[f"okuyucu-rehber-v{v}/{n}.md" for v in (1, 2) for n in ("PROTOKOL", "GOREVLER", "OLCUTLER", "CEVAPLAR", "SONUC")],
]
COMPARE = [
    "README.md", "ESLEME.md",
    *[f"KARSILASTIRMA-TUR{i}.md" for i in range(1, 6)],
    "KARSILASTIRMA-OKUYUCU.md", "KARSILASTIRMA-EGIM-GRAM.md", "KARSILASTIRMA-VANDIVER-BOLUNEBILIRLIK.md",
    "DEGISMEZ-KATMAN.md",
    *[f"degismez-katman-v1/{n}.md" for n in ("PROTOKOL", "OZ", "GOREVLER", "OLCUTLER", "CEVAPLAR", "SONUC")],
    # v2: HAM.md is left out: it quotes code from the original release, which carries no licence.
    # ANAHTAR.json pins every excerpt to its file, lines and SHA-256 instead.
    *[f"degismez-katman-v2/{n}.md" for n in ("PROTOKOL", "OZ", "GOREVLER", "OLCUTLER", "CEVAPLAR", "SONUC")],
    *[f"rehber-v3/{n}.md" for n in ("PROTOKOL", "GOREVLER", "OLCUTLER", "CEVAPLAR-A", "CEVAPLAR-B", "PUANLAMA", "SONUC")],
]
EXTRA = ["degismez-katman-v2/ANAHTAR.json"]  # copied as is, not as a page

OUT = Path(__file__).resolve().parents[1] / "lean-reader" / "kisa"
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
LOCAL = re.compile(r"[A-Za-z]:[/\\]TRAE[/\\](riemann-lean|grh-lean|lean-karsilastirma)((?:[/\\][^\s`)'\"]*)?)")


def local_name(m: re.Match) -> str:
    return m.group(1) + m.group(2).replace("\\", "/")


def title_of(text: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", text, re.M)
    return (m.group(1).strip() if m else fallback).replace('"', "'")


def rewrite(text: str, dest: str, selected: set[str]) -> str:
    here = posixpath.dirname(dest)

    def fix(m: re.Match) -> str:
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        path, _, anchor = target.partition("#")
        resolved = posixpath.normpath(posixpath.join(here, path))
        if resolved in selected:
            new = posixpath.relpath(resolved, here)
            new = new[:-3] + ".html" if new.endswith(".md") else new
            return f"[{label}]({new}{'#' + anchor if anchor else ''})"
        return f"{label} *(yayımlanmadı)*"

    text = LINK.sub(fix, text)
    return LOCAL.sub(local_name, text)


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    short_root, cmp_root = Path(sys.argv[1]), Path(sys.argv[2])
    pairs = [(short_root / s, s) for s in SHORT] + [(cmp_root / c, "karsilastirma/" + c) for c in COMPARE]
    selected = {d for _, d in pairs} | {"karsilastirma/" + e for e in EXTRA}
    hashes = {}
    for src, dest in pairs:
        raw = src.read_bytes()
        text = raw.decode("utf-8")
        body = rewrite(text, dest, selected)
        if LOCAL.search(body) or re.search(r"[A-Za-z]:\\\\", body):
            raise SystemExit("local path left in " + dest)
        page = f'---\nlayout: evidence\ntitle: "{title_of(text, dest)}"\nlang: {'en' if str(dest).endswith('.en.md') else 'tr'}\n---\n\n{body}'
        out = OUT / dest
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8", newline="\n")
        hashes[dest] = {"original_sha256": hashlib.sha256(raw).hexdigest(),
                        "copy_sha256": hashlib.sha256(page.encode("utf-8")).hexdigest()}
    for e in EXTRA:
        raw = (cmp_root / e).read_bytes()
        out = OUT / "karsilastirma" / e
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(raw)
        hashes["karsilastirma/" + e] = {"original_sha256": hashlib.sha256(raw).hexdigest(),
                                         "copy_sha256": hashlib.sha256(raw).hexdigest()}
    (OUT / "HASHES.json").write_text(json.dumps(hashes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(hashes)} dosya kopyalandı: {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
