#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KAIST 최명재 교수 · 미국 변호사시험 Torts 6강 — 72장 슬라이드 HTML 생성 & PNG 렌더.

슬라이드 정의: src/slides/lec{01..06}.py (COVER, SLIDES)
"""
import importlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from scripts_data import LECTURES

OUT_HTML = HERE / "slides_html"
OUT_PNG = ROOT / "slides"
for d in (OUT_HTML, OUT_PNG):
    d.mkdir(parents=True, exist_ok=True)

LOGO = "../../assets/kaist-logo.png"
SEP = "—"
COURSE = "미국 변호사시험 Torts 6강"
COURSE_PLAIN = "미국 변호사시험 Torts 6강"
LEC_SHORT = {
    1: "Torts의 큰 그림 & 고의 불법행위 I",
    2: "고의 불법행위 II & 항변사유",
    3: "과실 I — Duty와 Breach",
    4: "과실 II — 인과·배상·항변",
    5: "엄격책임 & 제조물책임",
    6: "명예훼손·사생활·사용자책임",
}
LEC_SHORT_SS = {
    1: "고의 불법행위 I · 신체",
    2: "고의 불법행위 II · 항변",
    3: "과실 I · Duty와 Breach",
    4: "과실 II · 인과·배상·항변",
    5: "엄격책임 · 제조물 책임",
    6: "명예훼손·사생활·MBE 전략",
}

_MODS = {}


def get_mod(i):
    if i not in _MODS:
        _MODS[i] = importlib.import_module(f"slides.lec{i:02d}")
    return _MODS[i]


def cover(lec):
    no = lec["no"]
    cv = get_mod(no).COVER
    series = []
    for L in LECTURES:
        on = " on" if L["no"] == no else ""
        series.append(f'<div class="s{on}"><b>{L["no"]}</b><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{LEC_SHORT_SS[L["no"]]}</span></div>')
    return f'''
<div class="slide cover">
  <div class="cv-wrap">
    <div class="cv-left" style="padding:32px 26px 22px 72px;">
      <img class="cv-logo" src="{LOGO}" alt="KAIST" style="height:34px;">
      <div class="cv-kicker" style="margin-top:16px; font-size:14.5px;">KAIST 창업원 · {COURSE}</div>
      <h1 class="cv-h1" style="font-size:46px; margin-top:8px;">{cv["h1"]}</h1>
      <div class="cv-rule" style="margin:12px 0 9px 0;"></div>
      <p class="cv-sub" style="font-size:17px;">{cv["sub"]}</p>
      <div class="cv-lecture" style="margin-top:10px; padding:6px 16px; font-size:16px;">제{no}강 <span>{lec["title"]}</span></div>
      <div class="cv-series" style="display:grid; grid-template-columns:1fr 1fr; gap:4px 8px; margin-top:auto; padding-top:10px;">
        {''.join(series)}
      </div>
      <div class="cv-bottom" style="font-size:11.5px;"><b>KAIST 창업원 최명재 교수</b> · 2027.01.01 기준 · 6강 × 12장 · {COURSE}</div>
    </div>
    <div class="cv-right">
      <div class="cv-right-inner" style="padding:30px;">
        {cv["visual"]}
        <div class="cv-right-cap">제{no}강 · 12장 · 약 10분<small>KAIST 창업원 최명재 교수</small></div>
      </div>
    </div>
  </div>
  <style>
    .slide.cover .cv-series .s{{font-size:11.8px; padding:3px 8px; gap:6px; white-space:nowrap;}}
    .slide.cover .cv-series .s b{{width:21px; height:21px; font-size:11px; border-radius:6px;}}
    .slide.cover .cv-left{{padding-bottom:18px;}}
  </style>
</div>'''


def page(lec_no, sid, kicker, title, lead, body):
    no = int(sid[1:])
    dots = "".join('<i class="on"></i>' if i == no else '<i></i>' for i in range(1, 13))
    lead_html = f'<p class="s-lead">{lead}</p>' if lead else ""
    return f'''
<div class="slide" id="{sid}">
  <div class="s-head">
    <div class="left">
      <div class="s-kicker">{kicker}</div>
      <h1 class="s-title">{title}</h1>
      {lead_html}
    </div>
    <div class="s-right">
      <img src="{LOGO}" alt="KAIST">
      <div class="s-chip-lecture">제{lec_no}강 <span>{LEC_SHORT[lec_no]}</span></div>
    </div>
  </div>
  <div class="s-body">
    {body}
  </div>
  <div class="s-foot">
    <span><b>KAIST 창업원</b> · {COURSE} — 미국 변호사시험(MBE) 불법행위법 핵심 정리</span>
    <span style="display:flex;align-items:center"><span class="dots">{dots}</span>KAIST 창업원 최명재 교수 · 제{lec_no}강 {no:02d} / 12</span>
  </div>
</div>'''


def wrap(html):
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="../slides.css">
<style>html,body{{margin:0;padding:0;width:1280px;height:720px;overflow:hidden;}}</style>
</head><body>{html}</body></html>'''


def build_html(only=None):
    out = []
    for lec in LECTURES:
        no = lec["no"]
        if only and no not in only:
            continue
        mod = get_mod(no)
        for s in lec["slides"]:
            sid = s["id"]
            if sid == "s01":
                html = cover(lec)
            else:
                d = mod.SLIDES[sid]
                html = page(no, sid, d["kicker"], d["title"], d.get("lead", ""), d["body"])
            path = OUT_HTML / f"lec{no}_{sid}.html"
            path.write_text(wrap(html), encoding="utf-8")
            out.append((no, sid, path))
    return out


def render_png(items, scale=1.0):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=scale)
        pg = ctx.new_page()
        for no, sid, path in items:
            pg.goto(path.as_uri())
            pg.wait_for_timeout(350)
            dest = OUT_PNG / f"lec{no}" / f"{sid}.png"
            dest.parent.mkdir(parents=True, exist_ok=True)
            pg.screenshot(path=str(dest), clip={"x": 0, "y": 0, "width": 1280, "height": 720})
        ctx.close(); b.close()


if __name__ == "__main__":
    only = None
    if "--only" in sys.argv:
        only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
    items = build_html(only)
    print("html built:", len(items))
    if "--no-png" not in sys.argv:
        render_png(items, scale=1.0)
        print("png rendered")
