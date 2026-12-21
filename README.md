# Kimia Tingkatan 4 KSSM — Mindmap Notes

Mindmap study notes for the KSSM Kimia Tingkatan 4 textbook (Malaysia), covering Bab 1–8.

**Changelog:** [v1.0](CHANGELOG.md) — initial public release.

Each chapter folder contains:

- **XMind map** (`.xmind`) — full topic tree: content sections and subtopics plus Inti Pati, Rumus & Unit, Eksperimen & Amali, Fakta Pantas, Glosari, and Soalan Ulang Kaji
- **FreeMind map** (`.mm`) — XML mindmap, importable into FreeMind or XMind
- **Printable pack** (`-print.pdf`, A4 landscape) — overview mindmap, one page per section, and an *Ulang Kaji Pantas* revision sheet
- **Black & white print pack** (`-print-bw.pdf`) — same layout, grayscale-optimised for mono laser printers (solid black root, dark-gray branch bars, white leaf cards, no colour tints)
- **HTML sources** (`-print.html`, `-print-bw.html`) — print-ready sources for the PDFs

## Chapters

| Bab | Tajuk | Tema | Sections | Topics | Print | B&W |
|---:|---|---|---:|---:|---|---|
| 01 | [Pengenalan kepada Kimia](bab-01-pengenalan-kepada-kimia/) | Tema 1 Kepentingan Kimia | 3 | 179 | [PDF](bab-01-pengenalan-kepada-kimia/bab-01-pengenalan-kepada-kimia-print.pdf) | [PDF](bab-01-pengenalan-kepada-kimia/bab-01-pengenalan-kepada-kimia-print-bw.pdf) |
| 02 | [Jirim dan Struktur Atom](bab-02-jirim-dan-struktur-atom/) | Tema 2 Asas Kimia | 4 | 222 | [PDF](bab-02-jirim-dan-struktur-atom/bab-02-jirim-dan-struktur-atom-print.pdf) | [PDF](bab-02-jirim-dan-struktur-atom/bab-02-jirim-dan-struktur-atom-print-bw.pdf) |
| 03 | [Konsep Mol, Formula dan Persamaan Kimia](bab-03-konsep-mol-formula-dan-persamaan-kimia/) | Tema 2 Asas Kimia | 4 | 272 | [PDF](bab-03-konsep-mol-formula-dan-persamaan-kimia/bab-03-konsep-mol-formula-dan-persamaan-kimia-print.pdf) | [PDF](bab-03-konsep-mol-formula-dan-persamaan-kimia/bab-03-konsep-mol-formula-dan-persamaan-kimia-print-bw.pdf) |
| 04 | [Jadual Berkala Unsur](bab-04-jadual-berkala-unsur/) | Tema 2 Asas Kimia | 7 | 284 | [PDF](bab-04-jadual-berkala-unsur/bab-04-jadual-berkala-unsur-print.pdf) | [PDF](bab-04-jadual-berkala-unsur/bab-04-jadual-berkala-unsur-print-bw.pdf) |
| 05 | [Ikatan Kimia](bab-05-ikatan-kimia/) | Tema 2 Asas Kimia | 7 | 212 | [PDF](bab-05-ikatan-kimia/bab-05-ikatan-kimia-print.pdf) | [PDF](bab-05-ikatan-kimia/bab-05-ikatan-kimia-print-bw.pdf) |
| 06 | [Asid, Bes dan Garam](bab-06-asid-bes-dan-garam/) | Tema 3 Interaksi antara Jirim | 11 | 431 | [PDF](bab-06-asid-bes-dan-garam/bab-06-asid-bes-dan-garam-print.pdf) | [PDF](bab-06-asid-bes-dan-garam/bab-06-asid-bes-dan-garam-print-bw.pdf) |
| 07 | [Kadar Tindak Balas](bab-07-kadar-tindak-balas/) | Tema 3 Interaksi antara Jirim | 4 | 269 | [PDF](bab-07-kadar-tindak-balas/bab-07-kadar-tindak-balas-print.pdf) | [PDF](bab-07-kadar-tindak-balas/bab-07-kadar-tindak-balas-print-bw.pdf) |
| 08 | [Bahan Buatan dalam Industri](bab-08-bahan-buatan-dalam-industri/) | Tema 4 Kimia Industri | 4 | 171 | [PDF](bab-08-bahan-buatan-dalam-industri/bab-08-bahan-buatan-dalam-industri-print.pdf) | [PDF](bab-08-bahan-buatan-dalam-industri/bab-08-bahan-buatan-dalam-industri-print-bw.pdf) |

Total: **2,040 topics** across **93 A4 landscape pages** (colour and B&W).

See [docs/PROJECT-OVERVIEW.md](docs/PROJECT-OVERVIEW.md) for the full section list and file links per chapter.

## Repository layout

```text
.
├── README.md
├── CHANGELOG.md
├── docs/
│   └── PROJECT-OVERVIEW.md
├── bab-01-pengenalan-kepada-kimia/
│   ├── bab-01-pengenalan-kepada-kimia.xmind
│   ├── bab-01-pengenalan-kepada-kimia.mm
│   ├── bab-01-pengenalan-kepada-kimia-print.pdf
│   ├── bab-01-pengenalan-kepada-kimia-print-bw.pdf
│   ├── bab-01-pengenalan-kepada-kimia-print.html
│   └── bab-01-pengenalan-kepada-kimia-print-bw.html
├── bab-02-jirim-dan-struktur-atom/
│   └── …
├── outlines/                    # chapter source outlines (JSON)
└── tools/                       # build, render, verify, overview and B&W scripts
```

Files follow the pattern `bab-<nn>-<slug>.{xmind,mm}` and `bab-<nn>-<slug>-print{,-bw}.{pdf,html}`.

## How to use

- **XMind**: open the `.xmind` file directly (XMind 2020+ / v26–27).
- **FreeMind**: open the `.mm` file in FreeMind, or import it into XMind (`File → Import → FreeMind`).
- **Print (colour)**: open `-print.pdf` and print at **100% scale**, A4 landscape (297 × 210 mm), no fit-to-page scaling. To print from a browser, open `-print.html` and use the browser's print dialog (A4 landscape, margins off, background graphics on).
- **Print (black & white)**: open `-print-bw.pdf` — same pages and layout, tuned for mono printers (black root, dark-gray branches, white leaf cards, black text, no colour tints).

## Rebuilding

Requires Python 3 with Playwright + Chromium, `xmllint`, and `pdfinfo` (Poppler).

```bash
python3 tools/build_all.py                       # rebuild and verify all 8 chapters
python3 tools/build.py outlines/bab-01-pengenalan-kepada-kimia.json
python3 tools/render_pdf.py bab-01-pengenalan-kepada-kimia/bab-01-pengenalan-kepada-kimia-print.html
python3 tools/verify.py outlines/bab-01-pengenalan-kepada-kimia.json
python3 tools/make_overview.py                   # regenerate docs/PROJECT-OVERVIEW.md
python3 tools/make_bw.py                         # regenerate the B&W print packs
```

`tools/make_bw.py` rewrites each `-print.html` to the grayscale palette and renders `-print-bw.pdf` with the same A4 landscape settings (requires Playwright Chromium and `pdfinfo`).

`tools/extract.py` extracts (OCR) chapter text from the textbook PDF for outline drafting. The PDF itself is not included; pass its path explicitly:

```bash
python3 tools/extract.py --pdf "/path/to/Buku Teks Kimia Ting 4 KSSM.pdf"
```

The textbook PDF embeds subset fonts without ToUnicode maps, so `tools/extract.py` OCRs each page with `tesseract -l msa+eng` and caches the text under `/tmp/kimia-t4/ocr`.

## Source and usage

Built from the KSSM Kimia Tingkatan 4 textbook (`Buku Teks Kimia Ting 4 KSSM.pdf`, KPM 2019). Textbook content © Kementerian Pendidikan Malaysia; these notes are a study aid derived from the textbook for personal revision.
