#!/usr/bin/env python3
"""Extract chapter text slices for the Kimia Tingkatan 4 textbook PDF.

The textbook PDF embeds subset fonts without ToUnicode maps, so pdftotext
returns garbled glyphs. We therefore OCR each page (tesseract, msa+eng)
into a cache under /tmp/kimia-t4/ocr and slice that.

Usage:
  python3 tools/extract.py --pdf "/path/to/Buku Teks Kimia Ting 4 KSSM.pdf"   # all chapters
  python3 tools/extract.py --chapter 1 --pdf "/path/to/book.pdf"
  python3 tools/extract.py --chapter 1 --out /tmp/kimia-t4/custom.txt
"""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = Path("/tmp/kimia-t4")


def page_text(pdf: str, pg: int) -> str:
    cached = WORK / "ocr" / f"p-{pg:03d}.txt"
    if cached.exists():
        return cached.read_text(errors="replace")
    cached.parent.mkdir(parents=True, exist_ok=True)
    pages_dir = WORK / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)
    img = pages_dir / f"p-{pg:03d}.png"
    if not img.exists():
        subprocess.run(
            ["pdftoppm", "-f", str(pg), "-l", str(pg), "-r", "200", "-png", "-singlefile", pdf, str(img.with_suffix(""))],
            check=True,
        )
    subprocess.run(
        ["tesseract", str(img), str(cached.with_suffix("")), "-l", "msa+eng", "--psm", "3"],
        check=True, capture_output=True,
    )
    return cached.read_text(errors="replace")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", type=int, default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--pdf", default=None, help="path to the textbook PDF (defaults to source_pdf in chapters.json)")
    args = ap.parse_args()

    cfg = json.loads((ROOT / "tools" / "chapters.json").read_text())
    pdf = args.pdf or cfg["source_pdf"]
    if not Path(pdf).exists():
        alt = ROOT / pdf
        if alt.exists():
            pdf = str(alt)
    WORK.mkdir(parents=True, exist_ok=True)
    chapters = cfg["chapters"]
    if args.chapter is not None:
        chapters = [c for c in chapters if c["chapter"] == args.chapter]
        if not chapters:
            raise SystemExit(f"unknown chapter {args.chapter}")

    for ch in chapters:
        a, b = ch["pages"]
        chunks = []
        for pg in range(a, b + 1):
            t = page_text(pdf, pg)
            chunks.append(f"===== PDF PAGE {pg} (buku m/s {pg - 10}) =====\n{t}")
        out = Path(args.out) if args.out else WORK / f"bab-{ch['chapter']}.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(chunks))
        print(f"bab-{ch['chapter']} pages {a}-{b} -> {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
