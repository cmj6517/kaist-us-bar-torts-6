#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""durations.json + scripts_data.py → data/course.js (슬라이드·오디오·자막 큐·타이밍)."""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from scripts_data import LECTURES, to_say


def split_sentences(text):
    """한국어 문장 경계로 자막 큐 분할 (문장 끝 . ? ! 뒤 공백)."""
    parts = re.split(r'(?<=[.?!])\s+', text.strip())
    out, buf = [], ""
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if len(p) < 12 and buf:
            buf += " " + p
        elif buf:
            out.append(buf); buf = p
        else:
            buf = p
    if buf:
        out.append(buf)
    # 너무 긴 문장은 쉼표 기준으로 한 번 더 나눔
    final = []
    for s in out:
        if len(s) > 120 and "," in s:
            bits = re.split(r'(?<=,)\s+', s)
            cur = ""
            for b in bits:
                if len(cur) + len(b) > 110 and cur:
                    final.append(cur.strip()); cur = b
                else:
                    cur = (cur + " " + b).strip()
            if cur:
                final.append(cur)
        else:
            final.append(s)
    return final


def fmt(sec):
    m = int(sec // 60); s = sec - m * 60
    return f"{m}분 {s:04.1f}초"


def main():
    durs = json.loads((ROOT / "audio" / "durations.json").read_text())
    # 통짜 연속 재생 트랙 실측 메타(src/build_full_audio.py → audio/full_tracks.json)
    full_path = ROOT / "audio" / "full_tracks.json"
    fulls = json.loads(full_path.read_text()) if full_path.exists() else {}
    lectures = []
    for lec in LECTURES:
        no = str(lec["no"])
        full = fulls.get(no)
        full_spans = {s["id"]: s for s in (full["slides"] if full else [])}
        slides, total = [], 0.0
        for s in lec["slides"]:
            d = float(durs[no][s["id"]])
            total += d
            sents = split_sentences(s["narration"])
            chars = sum(len(x) for x in sents)
            cues, acc = [], 0.0
            for sent in sents:
                st = round(d * acc / chars, 2)
                acc += len(sent)
                en = round(d * acc / chars, 2)
                cues.append({"t": st, "e": min(en, d), "text": sent})
            slide = {
                "id": s["id"], "no": int(s["id"][1:]),
                "nav": s["nav"], "narration": s["narration"],
                "src": f"slides/lec{no}/{s['id']}.png",
                "duration": round(d, 2), "cues": cues,
            }
            if full:
                sp = full_spans[s["id"]]
                slide["startSec"] = sp["startSec"]
                slide["endSec"] = sp["endSec"]
            slides.append(slide)
        lecture = {
            "id": f"lec{no}", "no": lec["no"], "tag": lec["tag"], "title": lec["title"],
            "subtitle": lec["subtitle"],
            "pdf": f"pdf/lec{no}.pdf",
            "durationSec": round(total, 2), "duration": fmt(total),
        }
        if full:
            lecture["fullAudio"] = full["file"]
            lecture["fullDurationSec"] = full["durationSec"]
        lecture["slides"] = slides
        lectures.append(lecture)
    data = {"presenter": "KAIST 최명재 교수", "org": "KAIST 창업원",
            "course": "미국 변호사시험 Torts 6강",
            "lectures": lectures}
    js = "/* KAIST 최명재 교수 · 미국 변호사시험 Torts 6강 — 강의 데이터 (자동 생성: src/build_data.py) */\n"
    js += "window.COURSE = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n"
    out = ROOT / "data" / "course.js"
    out.parent.mkdir(exist_ok=True)
    out.write_text(js, encoding="utf-8")
    for L in lectures:
        print(f"{L['tag']} {L['title']} — {L['duration']} ({L['durationSec']}s), {len(L['slides'])} slides, "
              f"cues={sum(len(x['cues']) for x in L['slides'])}")


if __name__ == "__main__":
    main()
