# 미국 변호사시험 Torts 6강 — 불법행위법 핵심 정리 (6강 × 12장 = 72장)

KAIST 창업원 **최명재 교수**의 「미국 변호사시험(MBE) Torts 6강」을 슬라이드 · 나레이션 · 자막 싱크로 듣는 정적 웹 강의 포털입니다.
강의마다 **10분 남짓 통짜 오디오 한 트랙**(`audio/lec{N}-full.mp3`)이라 **재생 버튼을 한 번 누르면 강의 끝까지 끊김 없이 연속 재생**되며, 12장 슬라이드와 자막·사이드바·진행 막대가 `audio.currentTime` 하나로 자동 동기화됩니다.

- **Vercel 프로덕션:** https://kaist-us-bar-torts-6.vercel.app/
- **GitHub Pages(백업):** https://cmj6517.github.io/kaist-us-bar-torts-6/
- **저장소:** https://github.com/cmj6517/kaist-us-bar-torts-6 (public · `main` 푸시 시 자동 배포)
- **목소리:** 최명재 님 본인 목소리 클론 — **`1번 아나운서형`** 참조음성 `tmp/cmj_ref3.wav` + Fish Audio **`s3-pro-free`** (`language="ko"`, 1.0x) + 방송용 EQ·컴프레서 체인. 모든 슬라이드 나레이션이 같은 목소리입니다.
- **템플릿:** 기존 `projects/kaist-ai-literacy-3/` · `projects/kaist-dark-factory-physical-ai/`의 구조·디자인을 그대로 재사용·확장 (화이트 바탕 · KAIST 블루 `#004191` · 우측 상단 KAIST 공식 로고 · 강사 표기 `KAIST 창업원 최명재 교수`).

## 강의 구성 (6강 × 12장 = 72장)

| 강의 | 주제 | 길이(통짜 트랙) | 슬라이드 | PDF |
|---|---|---|---|---|
| 제1강 | **Torts의 큰 그림 & 고의 불법행위 I (신체)** — Torts vs Contract vs Criminal · 4대 영역 지도 · Intent(Purpose·Substantial Certainty) · Transferred Intent · Battery(Vosburg v. Putney) · Assault · False Imprisonment · IIED(Bystander) · MBE 함정 비교표 · 미니 퀴즈 | **9분 28.6초** (568.64s) | 12장 | `pdf/lec1.pdf` |
| 제2강 | **고의 불법행위 II (재산) & 항변사유** — Trespass to Land · Trespass to Chattels vs Conversion · Consent(명시·묵시·범위 초과) · Self-Defense & Defense of Others · Defense of Property(Katko v. Briney) · Necessity(Public vs Private, Vincent v. Lake Erie) · Shopkeeper's Privilege · Discipline & Arrest | **9분 30.1초** (570.09s) | 12장 | `pdf/lec2.pdf` |
| 제3강 | **과실 불법행위 I: 주의의무(Duty)와 위반(Breach)** — Negligence 4요건 · Reasonable Person · 아동·전문가 기준 · Palsgraf(Cardozo vs Andrews) · Affirmative Duty(예외 4가지) · Landowner Duties · Learned Hand Formula(B < P × L) · Negligence Per Se · Res Ipsa Loquitur(Byrne v. Boadle) | **9분 37.0초** (577.00s) | 12장 | `pdf/lec3.pdf` |
| 제4강 | **과실 불법행위 II: 인과관계·손해배상·항변** — Actual Cause(But-For·Substantial Factor) · Alternative Liability(Summers v. Tice) · Proximate Cause · Eggshell Skull Rule · Intervening vs Superseding Cause · Damages(Collateral Source Rule·Mitigation) · NIED · Contributory · Last Clear Chance · Comparative · Assumption of Risk | **9분 13.2초** (553.16s) | 12장 | `pdf/lec4.pdf` |
| 제5강 | **엄격책임 & 제조물책임** — Wild vs Domestic Animals(One-Bite Rule) · Abnormally Dangerous Activities(6요소) · 제조물 책임 3대 청구원인 · Strict Liability 5요건(Commercial Supplier) · Defect 3유형(Manufacturing·Design·Failure to Warn) · Defenses(Comparative·Misuse·Assumption of Risk) · Learned Intermediary | **9분 42.8초** (582.82s) | 12장 | `pdf/lec5.pdf` |
| 제6강 | **명예훼손·사생활·사용자책임 & MBE 실전 전략** — Defamation 4요건(Libel vs Slander·Slander Per Se 4종) · Constitutional Limits(NYT v. Sullivan·Gertz) · Privacy 4유형 · Nuisance · Respondeat Superior(Frolic vs Detour) · Joint & Several(Contribution vs Indemnity) · MBE 3초 오답 소거 루틴 · 전 범위 치트시트 | **10분 07.8초** (607.75s) | 12장 | `pdf/lec6.pdf` |
| 합계 | | **57분 39.4초** (3,459.5s) | **72장** | 6종 (각 12쪽) + 치트시트 |

강의별 길이는 슬라이드 사이 0.35초 무음을 포함한 통짜 트랙(`audio/lec{N}-full.mp3`, 모노 44.1kHz 64kbps MP3, 약 4.2~4.6MB)의 실측 길이입니다(나레이션 순수 합계는 564.8 / 566.2 / 573.2 / 549.3 / 579.0 / 603.9s). 슬라이드별 원본 파일(`audio/lec1/s01.mp3` …)은 그대로 남아 있으며, `data/course.js`의 각 슬라이드에 통짜 트랙 기준 `startSec`/`endSec`이 들어 있습니다.

> 슬라이드별 원본 MP3 72개(`audio/lec{N}/s01..12.mp3`)는 재생성용으로 작업 폴더에 보관하지만, 저장소·배포 용량을 줄이기 위해 **git에는 통짜 트랙만 포함**합니다(`.gitignore`의 `audio/lec*/`).

## 기능

- **강의 뷰어:** 16:9 슬라이드 PNG(1280×720) + 슬라이드별 나레이션 + 실시간 한국어 자막(문장 단위 큐)
- **10분 통짜 연속 재생:** 강의 뷰어에 들어가면 `<audio id="narration-audio">`에 해당 강의의 `audio/lec{N}-full.mp3` 한 개만 로드. 재생 한 번으로 0:00 → 강의 끝까지 `audio.src` 교체 없이 끊김 없이 재생되고, `timeupdate`의 `currentTime` 하나로 슬라이드 이미지 · 자막 · 사이드바 활성/완료 ✓ · 지금/다음 · 시간 표시가 실시간 동기화됨
- **재생 제어:** 재생/일시정지, 이전·다음 슬라이드(해당 `startSec`으로 즉시 점프), ↺ 처음부터, 배속 1.0x / 1.25x / 1.5x, **강의 전체 길이 진행 막대(드래그 즉시 점프 + 12장 경계 눈금 11개)**, 자막 표시/숨기기, 전체 화면(버튼 · `F`), 키보드(←/→, Space, `F`, `Esc`), `navigator.mediaSession`(잠금 화면 · 이어폰 제어)
- **슬라이드 바로가기 칩(1~12):** 뷰어 하단에 12개 번호 칩 — 현재 장 표시 · 들은 장 초록색 · 클릭 즉시 해당 장으로 점프
- **강의 내 검색:** 사이드바 검색창에 단어를 입력하면 12장의 제목·나레이션 문장에서 필터링, `Enter`로 첫 일치 장으로 바로 이동
- **전체 검색(홈):** 72장 슬라이드의 강의 제목·슬라이드 제목·나레이션을 한 번에 검색해 해당 강·장으로 바로 이동
- **전체 화면 강의 모드:** 컨트롤 바 오른쪽 `전체 화면` 버튼 또는 슬라이드 오른쪽 위 아이콘으로 진입. Fullscreen API가 없거나 거부되는 환경은 CSS 고정 뷰포트 폴백(`body.is-fs-fallback`)으로 동일하게 동작하며, `Esc`·종료 버튼·브라우저 종료 모두 상태가 동기화됨
- **강의 목록:** 6강 카드 · 강의 진도(`localStorage`, `kubt6_progress_v1`) · 이어서 듣기
- **강의 종료:** 마지막 장이 끝나면 완강 배너와 다음 강 링크
- **자료(PDF):** 강의별 슬라이드 PDF 6종(`pdf/lec{1..6}.pdf`, 각 12쪽 · 1280×720 · 벡터 텍스트) + **전 범위 치트시트 PDF 1종**(`pdf/torts-cheatsheet.pdf`, A4 4쪽) — `#/pdf` 자료실 · 홈 자료 섹션 · 뷰어 상단에서 내려받기
- **반응형:** 데스크톱 1440×900 / 모바일 375×812 (가로 넘침 0)
- **URL 해시 라우팅:** `#/lec1/3` ~ `#/lec6/12` 장 직접 링크 · `#/pdf` 자료실

## 폴더 구조

```
projects/kaist-us-bar-torts-6/
├── index.html               # 셸(상단바 · #app · <audio id="narration-audio">)
├── assets/
│   ├── styles.css / app.js  # 홈 · 강의 뷰어 · 오디오/자막 싱크 · 진도 · 검색 · 바로가기 칩 · PDF 자료실
│   ├── kaist-logo.png       # KAIST 엠블럼
│   └── fonts/PretendardVariable.woff2
├── data/course.js           # 6강 메타 · 72장 슬라이드 · 자막 큐 · 오디오 길이(자동 생성)
├── slides/lec{1..6}/s{01..12}.png   # 1280×720 슬라이드 PNG 72장
├── audio/lec{1..6}-full.mp3         # 강의별 10분 통짜 연속 재생 트랙 6개 (모노 44.1kHz 64kbps)
├── audio/lec{1..6}/s{01..12}.mp3    # 슬라이드별 나레이션 72개 (로컬 보관 · git 제외)
├── audio/durations.json     # 슬라이드별 실제 오디오 길이(초)
├── audio/full_tracks.json   # 통짜 트랙 실측 길이 · 슬라이드 startSec/endSec (build_full_audio.py)
├── pdf/lec{1..6}.pdf        # 강의별 슬라이드 PDF (12쪽 · 벡터 텍스트, build_pdf.py)
├── pdf/torts-cheatsheet.pdf # 전 범위 치트시트 (A4 4쪽, build_cheatsheet.py)
├── vercel.json · .nojekyll · .gitignore
└── src/
    ├── scripts_data.py      # 대본 로더 + TTS 발음 치환표(PRON — 영문 법률 용어를 한글 발음으로)
    ├── scripts/lec{01..06}.py  # 72장 나레이션 대본
    ├── slide_kit.py         # 슬라이드 공통 컴포넌트(카드·표·흐름·KPI·콜아웃·비교…)
    ├── slides/lec{01..06}.py   # 72장 슬라이드 정의(COVER + SLIDES)
    ├── slides.css           # 슬라이드 디자인 시스템
    ├── build_slides.py      # 슬라이드 HTML 생성 + Playwright 1280×720 PNG 렌더
    ├── build_audio_fish.py  # Fish Audio s3-pro-free + tmp/cmj_ref3.wav → MP3 (EQ·loudnorm)
    ├── build_full_audio.py  # 슬라이드 MP3 12개 → lec{N}-full.mp3 (0.35s 무음 간격) + startSec/endSec 실측
    ├── build_data.py        # durations + full_tracks → course.js (자막 큐 · startSec/endSec · pdf 경로 포함)
    ├── build_pdf.py         # 슬라이드 HTML 12장 → 강의별 PDF 6종 (벡터 텍스트)
    ├── build_cheatsheet.py  # 전 범위 치트시트 HTML → pdf/torts-cheatsheet.pdf (A4 4쪽)
    ├── quick.py             # 강의별 빠른 빌드 + 넘침 검사
    └── check_audio.py       # 길이 이상(잘림) 클립 점검
```

## 빌드 (재생성)

```bash
cd projects/kaist-us-bar-torts-6
# 1) 슬라이드 PNG (LD_LIBRARY_PATH 필요)
LD_LIBRARY_PATH=/workspace/.pw-libs/usr/lib/x86_64-linux-gnu python3 src/build_slides.py
# 2) 목소리 TTS (vault secret FISH_AUDIO_API_KEY, 참조음성 tmp/cmj_ref3.wav) — 강의별로 이어서 생성
python3 src/build_audio_fish.py --lec 1 --workers 12
# 3) 통짜 연속 트랙(6개) → 강의 데이터(자막 큐·길이·startSec/endSec) · PDF · 치트시트
python3 src/build_full_audio.py
python3 src/build_data.py
LD_LIBRARY_PATH=/workspace/.pw-libs/usr/lib/x86_64-linux-gnu python3 src/build_pdf.py
LD_LIBRARY_PATH=/workspace/.pw-libs/usr/lib/x86_64-linux-gnu python3 src/build_cheatsheet.py
# 4) QA (Range 서버 자동 기동 · 데스크톱 1440×900 + 모바일 375×812)
LD_LIBRARY_PATH=/workspace/.pw-libs/usr/lib/x86_64-linux-gnu python3 /workspace/qa/kaist_us_bar_torts/qa_portal.py
#    라이브 QA: python3 /workspace/qa/kaist_us_bar_torts/qa_portal.py https://kaist-us-bar-torts-6.vercel.app
```

## QA

- `qa/kaist_us_bar_torts/slides/check_overflow.py` — 72장 슬라이드 HTML의 넘침·푸터 침범·헤더 겹침 자동 검사 (72/72 OK)
- `qa/kaist_us_bar_torts/slides/contact_lec{1..6}.png` — 강의별 12장 콘택트시트(육안 검수)
- `qa/kaist_us_bar_torts/qa_portal.py` (Playwright) — 데스크톱 1440×900 / 모바일 375×812에서 홈(6강 카드·로고·PDF·검색·치트시트 링크) · 1~6강 탭 전환(각 강의 오디오 소스·duration ≈ 실측값·슬라이드 12장·PDF 링크) · 뷰어(재생·칩 점프·사이드 검색·이전/다음·배속·자막·전체 화면 `F`/`Esc`·시크 동기화·딥링크 `#/lec6/12`) · PDF 자료실(6종 + 치트시트) · 통짜 MP3 6개 HTTP 200(`audio/mpeg`) · 슬라이드 72장 200 · PDF 7종 200(`application/pdf`) · Range 206 · 콘솔/페이지 오류 0 · 4xx/5xx 0 · 가로 넘침 0을 검사합니다.
- **QA 결과:** 로컬(Range 서버) **246/246 PASS** · **Vercel 라이브 246/246 PASS** · **GitHub Pages 라이브 246/246 PASS** (데스크톱 1440×900 + 모바일 375×812 각각, 콘솔/페이지 오류 0 · 4xx/5xx 0 · 가로 넘침 0)
- 대표 캡처: `downloads/kaist-us-bar-torts-desktop.png` · `downloads/kaist-us-bar-torts-mobile.png` · `downloads/kaist-us-bar-torts-slide.png`
- 리포트: `qa/kaist_us_bar_torts/report_{local,vercel,pages}.json`

## 참고

- 판례는 미국 Common Law·Restatement·MBE에서 널리 쓰이는 확립된 사례만 인용했습니다(*Vosburg v. Putney*, *Garratt v. Dailey*, *Palsgraf v. Long Island R.R.*, *United States v. Carroll Towing Co.*, *Byrne v. Boadle*, *Summers v. Tice*, *Rylands v. Fletcher*(엄격책임 계보), *New York Times Co. v. Sullivan*, *Gertz v. Robert Welch*, *Katko v. Briney*, *Vincent v. Lake Erie*, *Hamberger v. Eastman*, *Bystander* 등).
- 본문의 사례·수치는 설명을 위한 예시입니다.
- Vercel · GitHub는 각 사의 서비스명입니다.
- 2027-01-01 기준으로 제작했습니다.
