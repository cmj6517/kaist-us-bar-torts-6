#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""슬라이드별 MP3 12개 → 강의당 10분 통짜 MP3 하나(audio/lec{N}-full.mp3).

- 기존 audio/lec{1,2,3}/s01..s12.mp3 (모노 44.1kHz 64kbps)를 그대로 디코드해
  슬라이드 사이에 0.35초 무음을 넣어 순서대로 이어 붙이고,
  같은 포맷(모노 44.1kHz 64kbps MP3, Xing/LAME 헤더 포함)으로 한 번 인코드한다.
- 디코드한 실제 출력 PCM 기준으로 각 슬라이드의 startSec/endSec을 잰다.
- 결과: audio/lec{1..6}-full.mp3, audio/full_tracks.json
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 44100
CH = 1
BITRATE = "64k"
GAP_SEC = 0.35
GAP_SAMPLES = int(round(GAP_SEC * SR))
SLIDE_IDS = [f"s{i:02d}" for i in range(1, 13)]


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def decode_pcm(path: Path) -> bytes:
    out = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(path),
        "-f", "s16le", "-ac", str(CH), "-ar", str(SR), "-",
    ])
    return out


def probe(path: Path) -> dict:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "a:0",
        "-show_entries", "stream=codec_name,sample_rate,channels,bit_rate",
        "-show_entries", "format=duration,bit_rate,size",
        "-of", "json", str(path),
    ])
    return json.loads(out)


def rms(pcm: bytes, start_sample: int, n_samples: int) -> float:
    """int16 LE mono PCM 구간의 RMS."""
    import array
    a = array.array("h")
    a.frombytes(pcm[start_sample * 2:(start_sample + n_samples) * 2])
    if not a:
        return 0.0
    return (sum(v * v for v in a) / len(a)) ** 0.5


def build_lecture(no: int) -> dict:
    srcs = [ROOT / "audio" / f"lec{no}" / f"{sid}.mp3" for sid in SLIDE_IDS]
    parts = []          # (sid, pcm_bytes)
    for sid, p in zip(SLIDE_IDS, srcs):
        info = probe(p)
        st = info["streams"][0]
        assert st["codec_name"] == "mp3", (p, st)
        assert int(st["sample_rate"]) == SR and int(st["channels"]) == CH, (p, st)
        pcm = decode_pcm(p)
        parts.append((sid, pcm))

    # 조립: [슬라이드 오디오][0.35초 무음][다음 슬라이드 오디오]...
    silence = b"\x00\x00" * GAP_SAMPLES
    buf = bytearray()
    spans = []          # (sid, start_sample, end_sample) — 무음은 앞 슬라이드에 포함
    for i, (sid, pcm) in enumerate(parts):
        st_s = len(buf) // 2
        buf += pcm
        en_s = len(buf) // 2
        if i < len(parts) - 1:
            buf += silence
            en_s = len(buf) // 2
        spans.append((sid, st_s, en_s))

    out = ROOT / "audio" / f"lec{no}-full.mp3"
    run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "s16le", "-ar", str(SR), "-ac", str(CH), "-i", "pipe:0",
        "-c:a", "libmp3lame", "-b:a", BITRATE, "-ar", str(SR), "-ac", str(CH),
        "-write_xing", "1", "-id3v2_version", "3",
        "-metadata", f"title=미국 변호사시험 Torts 제{no}강 통짜 오디오",
        "-metadata", "artist=KAIST 최명재 교수",
        "-metadata", "album=미국 변호사시험 Torts 6강",
        str(out),
    ], input=bytes(buf))

    # 실제 출력 파일을 다시 디코드해 검증·실측
    dec = decode_pcm(out)
    total_samples = len(dec) // 2
    # MP3 인코더 패딩으로 ±수십 샘플 차이가 날 수 있음 → 50ms 이내 허용
    assert abs(total_samples - len(buf) // 2) < int(0.05 * SR), (total_samples, len(buf) // 2)
    expected_ms = len(buf) / 2 / SR * 1000
    fmt_info = probe(out)["format"]
    dur_probe = float(fmt_info["duration"])
    assert abs(dur_probe - expected_ms / 1000) < 0.05, (dur_probe, expected_ms / 1000)

    slides = []
    for idx, (sid, st_s, en_s) in enumerate(spans):
        # 경계 검증: 무음 구간(앞 슬라이드 끝 0.35초)의 가운데가 실제로 조용한지 확인
        if idx < len(spans) - 1:
            mid = en_s - GAP_SAMPLES // 2
            quiet = rms(dec, mid - 1000, 2000)
            after = rms(dec, en_s + 500, 8000)
            assert quiet < 120, (no, sid, quiet)
            assert after > quiet, (no, sid, after, quiet)
        slides.append({
            "id": sid,
            "startSec": round(st_s / SR, 2),
            "endSec": round(en_s / SR, 2),
        })

    full_dur = round(total_samples / SR, 2)
    slides[-1]["endSec"] = full_dur          # 마지막 슬라이드 endSec === fullDurationSec
    slides[0]["startSec"] = 0.0
    # 슬라이드 연속성: endSec[i] === startSec[i+1]
    for a, b in zip(slides, slides[1:]):
        assert abs(a["endSec"] - b["startSec"]) < 1e-9, (a, b)

    res = {
        "no": no,
        "file": f"audio/lec{no}-full.mp3",
        "durationSec": full_dur,
        "durationFfprobe": round(dur_probe, 3),
        "bytes": out.stat().st_size,
        "format": {"codec": "mp3", "sampleRate": SR, "channels": CH, "bitrate": BITRATE},
        "gapSec": GAP_SEC,
        "slides": slides,
    }
    return res


def main():
    tracks = {}
    for no in range(1, 7):
        t = build_lecture(no)
        tracks[str(no)] = t
        print(f"제{no}강 → {t['file']}  {t['durationSec']}s ({t['durationSec']//60:.0f}분 {t['durationSec']%60:.1f}초)"
              f"  {t['bytes']/1048576:.2f} MB  slides={len(t['slides'])}")
        for s in t["slides"]:
            print(f"   {s['id']}: {s['startSec']:>7.2f} → {s['endSec']:>7.2f}")
    meta = ROOT / "audio" / "full_tracks.json"
    meta.write_text(json.dumps(tracks, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", meta.relative_to(ROOT))


if __name__ == "__main__":
    main()
