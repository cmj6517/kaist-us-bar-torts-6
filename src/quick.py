#!/usr/bin/env python3
"""강의별 빠른 빌드+넘침 검사: python3 src/quick.py 2,3"""
import sys, os
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import build_slides as B
from playwright.sync_api import sync_playwright

JS = Path('/workspace/qa/kaist_us_bar_torts/slides/check_overflow.py').read_text().split('JS = r"""')[1].split('"""')[0]

nums = [int(x) for x in sys.argv[1].split(',')]
items = B.build_html(set(nums))
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 1280, 'height': 720})
    pg = ctx.new_page()
    for no, sid, path in items:
        pg.goto(path.as_uri()); pg.wait_for_timeout(280)
        r = pg.evaluate(JS)
        dest = ROOT / 'slides' / f'lec{no}' / f'{sid}.png'
        dest.parent.mkdir(parents=True, exist_ok=True)
        pg.screenshot(path=str(dest), clip={'x': 0, 'y': 0, 'width': 1280, 'height': 720})
        if r['issues']:
            bad += 1
            print('!!', path.stem, r['issues'][:3], '' if r.get('cover') else f"body {r.get('bodyScroll')}/{r.get('bodyH')}")
    b.close()
print(f'built {len(items)} slides, issues {bad}')
