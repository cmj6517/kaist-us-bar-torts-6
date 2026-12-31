#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""슬라이드 HTML 12장 → 강의별 PDF 6종 (pdf/lec{1..6}.pdf, 1280×720 · 벡터 텍스트)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfWriter, PdfReader

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
HTML_DIR = HERE / "slides_html"
TMP = Path("/workspace/tmp/kubt6/pdf_parts")
LOGO_PRINT = (HERE / "kaist-logo-print.png").as_uri()  # 514×153 로고를 42%로 줄여 PDF 임베드 용량 절감
TMP.mkdir(parents=True, exist_ok=True)
OUT = ROOT / "pdf"
OUT.mkdir(exist_ok=True)

PRINT_CSS = """
@page { size: 1280px 720px; margin: 0; }
html, body { width:1280px; height:720px; margin:0; padding:0; overflow:hidden; -webkit-print-color-adjust:exact; print-color-adjust:exact; }
"""


def main():
    writer_meta = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_context(viewport={"width": 1280, "height": 720}).new_page()
        for no in range(1, 7):
            parts = []
            for i in range(1, 13):
                html = HTML_DIR / f"lec{no}_s{i:02d}.html"
                pg.goto(html.as_uri())
                pg.add_style_tag(content=PRINT_CSS)
                pg.evaluate("(src) => { for (const im of document.querySelectorAll('img')) im.src = src; }", LOGO_PRINT)
                pg.wait_for_timeout(300)
                out = TMP / f"lec{no}_{i:02d}.pdf"
                pg.pdf(path=str(out), width="1280px", height="720px",
                       print_background=True, margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                       prefer_css_page_size=True)
                parts.append(out)
            w = PdfWriter()
            for part in parts:
                r = PdfReader(str(part))
                assert len(r.pages) == 1, (part, len(r.pages))
                w.add_page(r.pages[0])
            w.add_metadata({"/Title": f"미국 변호사시험 Torts 6강 — 제{no}강 슬라이드",
                            "/Author": "KAIST 창업원 최명재 교수",
                            "/Subject": "미국 변호사시험 Torts 6강"})
            dest = OUT / f"lec{no}.pdf"
            with open(dest, "wb") as f:
                w.write(f)
            writer_meta[no] = dest.stat().st_size
            print(f"pdf/lec{no}.pdf  {dest.stat().st_size/1024:.0f} KB  pages={len(parts)}")
        b.close()


if __name__ == "__main__":
    main()
