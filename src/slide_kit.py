# -*- coding: utf-8 -*-
"""다크 팩토리 & 피지컬 AI 10강 — 슬라이드 공통 컴포넌트 (white · KAIST blue 디자인 시스템)."""

CCOL = {"blue": "#0066CC", "red": "#d81e3f", "green": "#0d7a4b", "amber": "#b56a00", "slate": "#4d5d78", "navy": "#004191"}
CBG = {"blue": "var(--b1)", "red": "var(--red-bg)", "green": "var(--green-bg)", "amber": "var(--amber-bg)", "slate": "#eef1f6", "navy": "var(--b1)"}
CLINE = {"blue": "var(--b2)", "red": "var(--red-line)", "green": "var(--green-line)", "amber": "var(--amber-line)", "slate": "#dde3ec", "navy": "var(--b2)"}
NTXT = {"blue": "var(--b7)", "red": "#a30f2c", "green": "#083a25", "amber": "#6b4200", "slate": "#334155", "navy": "var(--b7)"}


def chip(t, c="blue"):
    return f'<span class="chip {c}">{t}</span>'


def nb(n, c=""):
    return f'<span class="numball {"" if c == "blue" else c}">{n}</span>'


def callout(kind, tag, body, style=""):
    k = {"tip": "tip", "warn": "warn", "ok": "ok", "gate": "gate"}[kind]
    return (f'<div class="callout {k}" style="align-items:center; {style}">'
            f'<span class="ct">{tag}</span><div>{body}</div></div>')


def card(t, d, n=None, c="blue", foot=None, tag=None, minh=None, style=""):
    col = CCOL[c]
    nb_html = f'<span class="numball{" " + c if c != "blue" else ""}" style="width:28px;height:28px;font-size:14px;{"background:" + col + ";" if c not in ("blue", "navy") else ""}">{n}</span>' if n is not None else ""
    tag_html = f'<span class="chip {c if c != "navy" else "blue"}" style="margin-left:auto;">{tag}</span>' if tag else ""
    foot_html = (f'<div style="margin-top:auto; background:{CBG[c]}; border:1px solid {CLINE[c]}; border-radius:9px; '
                 f'padding:6px 10px; font-size:13px; font-weight:800; color:{NTXT[c]}; line-height:1.35;">{foot}</div>') if foot else ""
    mh = f"min-height:{minh}px;" if minh else ""
    head = (f'<div style="display:flex; align-items:center; gap:8px; margin-bottom:6px;">{nb_html}'
            f'<h3 style="margin:0; font-size:{18 if n is not None else 17.5}px; line-height:1.25;">{t}</h3>{tag_html}</div>') if (n is not None or tag) else f'<h3 style="margin:0 0 6px 0; font-size:17.5px;">{t}</h3>'
    return (f'<div class="card {"soft" if c == "slate" else c if c in ("red", "green", "amber") else "blue" if False else ""}" '
            f'style="border-top:5px solid {col}; padding:12px 14px; display:flex; flex-direction:column; {mh} {style}">'
            f'{head}<p style="font-size:14px; line-height:1.5; color:var(--slate);">{d}</p>{foot_html}</div>')


def cards(items, cols=3, gap=12, minh=None):
    parts = []
    for it in items:
        if isinstance(it, dict):
            kw = dict(it); kw.setdefault("minh", minh)
            parts.append(card(**kw))
        else:
            parts.append(it)
    return f'<div style="display:grid; grid-template-columns:repeat({cols},1fr); gap:{gap}px;">{"".join(parts)}</div>'


def kpis(items, cols=None, gap=12):
    cols = cols or len(items)
    out = ""
    for v, lb, sub, c in items:
        col = CCOL[c]
        out += (f'<div style="border:1.5px solid {CLINE[c]}; border-radius:14px; padding:12px 14px; background:{CBG[c]}; text-align:center;">'
                f'<div style="font-size:34px; font-weight:900; color:{col}; line-height:1.05; letter-spacing:-0.02em;">{v}</div>'
                f'<div style="font-size:14.5px; font-weight:900; color:var(--b9); margin-top:4px;">{lb}</div>'
                f'<div style="font-size:12.5px; color:var(--slate); line-height:1.35; margin-top:3px;">{sub}</div></div>')
    return f'<div style="display:grid; grid-template-columns:repeat({cols},1fr); gap:{gap}px;">{out}</div>'


def flow(nodes, ic=True):
    """nodes: (title, sub, cls) cls in '', 'blue', 'gate', 'green'"""
    html = ""
    for i, (t, s, c) in enumerate(nodes):
        if i:
            html += '<div class="arr">→</div>'
        html += (f'<div class="fl {c}" style="flex:1; padding:11px 7px;">'
                 f'{"<div class=\"ic\">" + str(i + 1) + "</div>" if ic else ""}'
                 f'<div class="t" style="font-size:16px;">{t}</div><div class="s">{s}</div></div>')
    return f'<div class="flowline">{html}</div>'


def vflow(nodes, gap=6):
    """세로 흐름: [박스] ↓ [박스]"""
    html = ""
    for i, (t, s, c) in enumerate(nodes):
        if i:
            html += '<div style="text-align:center; color:var(--b5); font-weight:900; font-size:16px; line-height:1;">↓</div>'
        col = CCOL.get(c or "slate")
        bg = CBG.get(c or "slate")
        html += (f'<div style="background:{bg}; border:1.5px solid {CLINE.get(c or "slate")}; border-radius:11px; padding:8px 12px;">'
                 f'<div style="font-size:15px; font-weight:900; color:var(--b9); line-height:1.25;">{t}</div>'
                 f'<div style="font-size:12.5px; color:var(--slate); line-height:1.35; margin-top:2px;">{s}</div></div>')
    return f'<div style="display:flex; flex-direction:column; gap:{gap}px;">{html}</div>'


def steps(items, cols=2, gap=10):
    out = ""
    for i, (t, d, c) in enumerate(items):
        col = CCOL[c]
        out += (f'<div class="stepcard" style="padding:10px 12px;">'
                f'<span class="numball{" " + c if c != "blue" else ""}" style="width:26px; height:26px; font-size:13px; {"background:" + col + ";" if c != "blue" else ""}">{i + 1}</span>'
                f'<div><h4 style="font-size:15.5px;">{t}</h4><p style="font-size:13px;">{d}</p></div></div>')
    return f'<div style="display:grid; grid-template-columns:repeat({cols},1fr); gap:{gap}px;">{out}</div>'


def table(headers, rows, aligns=None, widths=None, fs=13.5, hl_rows=None):
    align = aligns or ["l"] * len(headers)
    cg = "".join(f'<col style="width:{w}">' for w in widths) if widths else ""
    th = "".join(f'<th class="{"c" if a == "c" else ""}">{h}</th>' for h, a in zip(headers, align))
    body = ""
    for ri, r in enumerate(rows):
        cls = ' class="gate"' if (hl_rows and ri in hl_rows) else ""
        tds = "".join(f'<td class="{"c" if a == "c" else ""}">{c}</td>' for c, a in zip(r, align))
        body += f'<tr{cls}>{tds}</tr>'
    return (f'<table class="t" style="font-size:{fs}px;">{("<colgroup>" + cg + "</colgroup>") if cg else ""}'
            f'<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>')


def bars(items, unit=""):
    out = ""
    for lb, pct, val, c in items:
        cls = "fill g" if c == "green" else "fill"
        out += (f'<div class="bar-row"><span class="lb" style="width:132px; font-size:13.5px;">{lb}</span>'
                f'<div class="bg"><div class="{cls}" style="width:{pct}%"></div></div>'
                f'<span class="val" style="width:92px;">{val}{unit}</span></div>')
    return out


def timeline(items):
    out = ""
    for tm, t, s, c in items:
        out += (f'<div class="tn {"end" if c == "green" else ""}" style="{"flex:" + str(c[1]) + ";" if isinstance(c, str) and c.startswith("f") else ""}">'
                f'<span class="tm">{tm}</span><div class="t">{t}</div><div class="s">{s}</div></div>')
    return f'<div class="tl">{out}</div>'


def tick(items, c=""):
    return f'<ul class="tick {c}" style="margin:0;">' + "".join(f'<li>{x}</li>' for x in items) + "</ul>"


def arch(rows):
    """rows: list of dict(label, cls, boxes=[(title, sub)]) — ISA-95 / 3층 아키텍처용."""
    out = ""
    for r in rows:
        c = r.get("cls", "blue")
        col = CCOL[c]
        boxes = "".join(
            f'<div style="flex:1; background:#fff; border:1.5px solid {CLINE[c]}; border-radius:9px; padding:7px 11px;">'
            f'<div style="font-size:14px; font-weight:900; color:var(--b9); line-height:1.25;">{b[0]}</div>'
            f'<div style="font-size:12.3px; color:var(--slate); line-height:1.35; margin-top:1px;">{b[1]}</div></div>'
            for b in r["boxes"])
        out += (f'<div style="display:flex; align-items:stretch; gap:10px;">'
                f'<div style="width:124px; flex:none; background:{col}; color:#fff; border-radius:10px; padding:8px 10px; font-size:12.5px; font-weight:900; display:flex; flex-direction:column; justify-content:center; line-height:1.3;">{r["label"]}</div>'
                f'<div style="flex:1; display:flex; gap:8px; background:{CBG[c]}; border:1.5px solid {CLINE[c]}; border-radius:11px; padding:8px;">{boxes}</div></div>')
    return f'<div style="display:flex; flex-direction:column; gap:7px;">{out}</div>'


def strip(label, html, c="blue"):
    return (f'<div style="display:flex; gap:10px; align-items:flex-start; background:{CBG[c]}; border:1.5px solid {CLINE[c]}; border-radius:12px; padding:9px 14px;">'
            f'<div style="flex:none; font-size:12.5px; font-weight:900; color:#fff; background:{CCOL[c]}; border-radius:6px; padding:3px 8px; margin-top:1px;">{label}</div>'
            f'<div style="font-size:14.5px; color:var(--b9); line-height:1.5;">{html}</div></div>')


def box(title, items, c="blue", w=None):
    col = CCOL[c]
    lis = "".join(f'<div style="display:flex; gap:7px; font-size:13.5px; line-height:1.42; color:var(--ink2); margin-bottom:5px;">'
                  f'<span style="color:{col}; font-weight:900; flex:none;">•</span><span>{x}</span></div>' for x in items)
    return (f'<div style="flex:{w or 1}; min-width:0; border:1.5px solid {CLINE[c]}; border-radius:14px; overflow:hidden; background:#fff; display:flex; flex-direction:column;">'
            f'<div style="background:{col}; color:#fff; padding:7px 13px; font-size:15px; font-weight:900;">{title}</div>'
            f'<div style="padding:10px 13px 8px 13px; flex:1;">{lis}</div></div>')


def row(html_list, gap=12, align="stretch"):
    return f'<div style="display:flex; gap:{gap}px; align-items:{align};">' + "".join(html_list) + "</div>"


def grid(html_list, cols=2, gap=12):
    return f'<div style="display:grid; grid-template-columns:repeat({cols},1fr); gap:{gap}px;">' + "".join(html_list) + "</div>"


def mt(html, px=14):
    return f'<div style="margin-top:{px}px;">{html}</div>'


def hlabel(t, c="blue"):
    return f'<div style="font-size:14px; font-weight:900; color:{CCOL[c]}; letter-spacing:0.02em; margin:0 0 7px 0;">{t}</div>'


def compare(left_title, left_items, right_title, right_items, lsub="BEFORE", rsub="AFTER"):
    def side(title, items, c, sub):
        lis = "".join(f'<div style="background:#fff; border:1px solid {CLINE[c]}; border-radius:8px; padding:6px 10px; font-size:13.3px; color:var(--ink2); line-height:1.4;">{x}</div>' for x in items)
        return (f'<div style="flex:1; min-width:0; background:{CBG[c]}; border:1.5px solid {CLINE[c]}; border-radius:14px; padding:11px 13px;">'
                f'<div style="display:flex; align-items:center; gap:8px; margin-bottom:8px;"><span class="chip {c if c != "navy" else "blue"}">{sub}</span>'
                f'<b style="font-size:16px; color:{NTXT[c]};">{title}</b></div>'
                f'<div style="display:flex; flex-direction:column; gap:5px;">{lis}</div></div>')
    return f'<div style="display:flex; gap:12px; align-items:stretch;">{side(left_title, left_items, "red", lsub)}<div class="arr" style="font-size:24px;">→</div>{side(right_title, right_items, "blue", rsub)}</div>'


def matrix(tl, tr, bl, br, tl_t="", tr_t="", bl_t="", br_t=""):
    def cell(tag, body, c):
        col = CCOL[c]
        return (f'<div style="background:{CBG[c]}; border:1.5px solid {CLINE[c]}; border-radius:13px; padding:11px 13px;">'
                f'<div style="font-size:12px; font-weight:900; letter-spacing:0.08em; color:{col}; margin-bottom:4px;">{tag}</div>'
                f'<div style="font-size:13.8px; line-height:1.45; color:var(--ink2);">{body}</div></div>')
    return (f'<div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">'
            f'{cell(tl_t, tl, "red")}{cell(tr_t, tr, "blue")}{cell(bl_t, bl, "amber")}{cell(br_t, br, "green")}</div>')


def cover_visual(pill, cells, cols=2, sub=None):
    """표지 오른쪽(짙은 남색) 비주얼: 둥근 흰 pill + 2열 카드 그리드."""
    cs = "".join(
        f'<div style="background:rgba(255,255,255,0.10); border:1.5px solid rgba(140,185,255,0.55); border-radius:14px; padding:11px 12px;">'
        f'<div style="font-size:11.5px; font-weight:800; color:#8fb3ea; letter-spacing:0.08em;">{n}</div>'
        f'<div style="font-size:17px; font-weight:900; color:#fff; margin-top:2px; line-height:1.2;">{t}</div>'
        f'<div style="font-size:12.3px; color:#b9cdf7; margin-top:3px; line-height:1.35;">{s}</div></div>'
        for n, t, s in cells)
    subh = f'<div style="color:#9dc0ff; font-size:12.5px; font-weight:700; margin-top:6px; letter-spacing:0.08em; text-align:center;">{sub}</div>' if sub else ""
    return (f'<div style="width:100%; max-width:340px;">'
            f'<div style="text-align:center; margin-bottom:12px;"><span style="display:inline-block; background:#fff; color:#004191; border-radius:999px; padding:7px 20px; font-size:18.5px; font-weight:900;">{pill}</span>{subh}</div>'
            f'<div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">{cs}</div></div>')
