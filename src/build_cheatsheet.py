#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""전 범위 치트시트 HTML → pdf/torts-cheatsheet.pdf (A4 4쪽 · 벡터 텍스트)."""
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "pdf" / "torts-cheatsheet.pdf"
TMP_HTML = Path("/workspace/tmp/kubt6/torts-cheatsheet.html")
TMP_HTML.parent.mkdir(parents=True, exist_ok=True)
LOGO = (HERE / "kaist-logo-print.png").as_uri()
FONT = (ROOT / "assets" / "fonts" / "PretendardVariable.woff2").as_uri()

CSS = """
@font-face{font-family:'Pretendard Variable';src:url('%s') format('woff2-variations');font-weight:45 920;font-display:block;}
@page{size:A4 portrait;margin:0;}
*{box-sizing:border-box;}
html,body{margin:0;padding:0;background:#fff;}
body{font-family:'Pretendard Variable',sans-serif;color:#0c1526;-webkit-print-color-adjust:exact;print-color-adjust:exact;}
.page{width:210mm;height:297mm;padding:12mm 12mm 10mm 12mm;position:relative;page-break-after:always;overflow:hidden;background:#fff;}
.page:last-child{page-break-after:auto;}
.page::before{content:"";position:absolute;left:0;top:0;width:2.4mm;height:100%;background:linear-gradient(180deg,#004191,#0066CC 55%,#39a1f0);}
.ph{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:2px solid #004191;padding-bottom:2.2mm;margin-bottom:3.2mm;}
.ph .k{font-size:8.2pt;font-weight:800;letter-spacing:0.12em;color:#0066CC;}
.ph h1{margin:0.6mm 0 0 0;font-size:19pt;font-weight:900;letter-spacing:-0.02em;color:#0a1c4a;line-height:1.15;}
.ph h1 em{font-style:normal;color:#0066CC;}
.ph img{height:7.5mm;width:auto;}
.foot{position:absolute;left:12mm;right:12mm;bottom:5mm;display:flex;justify-content:space-between;font-size:7pt;color:#7c8ba3;border-top:1px solid #e3eaf5;padding-top:1.6mm;}
.foot b{color:#004191;}
h2{font-size:12pt;font-weight:900;color:#fff;background:#004191;display:inline-block;border-radius:1.4mm;padding:0.8mm 2.8mm;margin:3.6mm 0 1.8mm 0;}
h2:first-of-type{margin-top:0;}
h3{font-size:9.4pt;font-weight:900;color:#0a1c4a;margin:0 0 1mm 0;}
p{margin:0 0 1.2mm 0;font-size:9.6pt;line-height:1.42;color:#26354f;}
b{color:#004191;font-weight:800;}
table{width:100%;border-collapse:collapse;font-size:9.9pt;line-height:1.36;margin-bottom:2.0mm;}
th{background:#004191;color:#fff;text-align:left;padding:1.3mm 1.9mm;font-weight:800;font-size:9.5pt;}
td{padding:1.35mm 1.9mm;border-bottom:1px solid #d5dfee;vertical-align:top;color:#26354f;}
tr:nth-child(even) td{background:#f6f9fe;}
td.k{font-weight:800;color:#0a1c4a;white-space:nowrap;}
.box{border:1px solid #b9cdf7;background:#EBF2FB;border-radius:1.8mm;padding:2.1mm 2.8mm;font-size:9.5pt;line-height:1.42;margin-bottom:2mm;}
.box.red{border-color:#f3b5c2;background:#fdeef1;}
.box.amber{border-color:#f0d094;background:#fff6e4;}
.box.green{border-color:#a9dfc2;background:#e8f8ef;}
.box .t{font-weight:900;color:#004191;margin-right:1.2mm;}
.box.red .t{color:#a30f2c;} .box.amber .t{color:#6b4200;} .box.green .t{color:#083a25;}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm;}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:1.6mm;}
ol,ul{margin:0 0 1.2mm 0;padding-left:4.2mm;}
li{font-size:9.4pt;line-height:1.42;margin-bottom:0.5mm;}
.small{font-size:7.6pt;color:#4d5d78;line-height:1.38;}
.rule{border:1.5px solid #004191;border-radius:2mm;padding:2mm 2.6mm;margin-bottom:1.8mm;}
.rule .h{font-size:9pt;font-weight:900;color:#004191;margin-bottom:0.6mm;}
"""


def tbl(headers, rows, widths=None):
    cg = ""
    if widths:
        cg = "<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>"
    th = "".join(f"<th>{h}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table>{cg}<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>"


def box(t, body, cls=""):
    return f'<div class="box {cls}"><span class="t">{t}</span>{body}</div>'


def page(no, total, kicker, title, content):
    return (f'<div class="page"><div class="ph"><div><div class="k">{kicker}</div><h1>{title}</h1></div>'
            f'<img src="{LOGO}" alt="KAIST"></div>{content}'
            f'<div class="foot"><span><b>KAIST 창업원 최명재 교수</b> · 미국 변호사시험 Torts 6강 — 전 범위 치트시트</span>'
            f'<span>{no} / {total}</span></div></div>')


P1 = page(1, 4, "LECTURE 1 · LECTURE 2", "고의 불법행위 &amp; <em>항변사유</em>",
          '<h2>제1강 · 고의 불법행위 I (신체)</h2>' +
          tbl(["항목", "내용"], [
              ["<span class='k'>Intent</span>", "결과를 일으키려는 <b>Purpose</b> 또는 거의 확실하다는 <b>Substantial Certainty</b>. 결과의 속성까지 의도할 필요 없음. 정신능력은 따지지 않음(McGuire v. Almy)"],
              ["<span class='k'>Transferred Intent</span>", "대상·불법행위가 바뀌어도 의도가 이동. <b>Battery · Assault · False Imprisonment · Trespass to Land · Trespass to Chattels</b> 5가지에만 적용 — <b>IIED 제외</b>"],
              ["<span class='k'>Battery</span>", "의도적 행위 + 해롭거나 모욕적인 접촉 + 인과관계. 손해 불요 · 옷·소지품 접촉 포함(Fisher v. Carrousel) · <b>Recklessness는 고의 아님</b> · Vosburg v. Putney · Eggshell Skull Rule"],
              ["<span class='k'>Assault</span>", "의도적 행위 + 곧바로 접촉이 일어나리라는 <b>Apprehension(예상)</b> + <b>임박</b>. 겁먹음이 아니라 예상 · 접촉 없어도 성립 · 말만으로는 부족"],
              ["<span class='k'>False Imprisonment</span>", "의도적 행위 + 실제 구금(범위 안에 가둠) + 인과관계 + <b>구금의 인식 또는 손해</b>. 벽이 없어도 · 탈출구 미고지 포함 · 알면서 남으면 아님"],
              ["<span class='k'>IIED</span>", "극단적·비인도적 행위(Extreme &amp; Outrageous) + 의도 또는 Recklessness + 인과관계 + <b>Severe Emotional Distress</b>. Bystander: 현장에 있었고 · 가족 등 밀접 · 예견 가능. 공인은 Actual Malice(Hustler v. Falwell)"],
          ], ["16%", "84%"]) +
          '<h2>제2강 · 고의 불법행위 II (재산) &amp; 항변사유</h2>' +
          tbl(["항목", "내용"], [
              ["<span class='k'>Trespass to Land</span>", "물리적 침입 + 침입의 의도(소유자·손해를 몰라도 성립 — <b>실수는 항변 불가</b>). 손해 불요 · 상공·지하 포함 · 요구 후 남는 것도 침입"],
              ["<span class='k'>Chattels vs Conversion</span>", "<b>침해의 정도</b>가 기준 — 가벼운 간섭이면 Chattels(실제 손해: 임대료·수리비), 사용을 사실상 빼앗으면 Conversion(<b>그 때·장소의 시장가격, 물건 전체 가치</b>). 선의 매수자도 반환"],
              ["<span class='k'>Consent</span>", "명시·묵시 동의 → 고의 불법행위 불성립. <b>범위를 넘으면</b> 동의가 없었던 것 · 속임수 동의 무효 · 동의 능력 없는 사람의 동의 무효 · 위법 행위에 대한 동의 무효"],
              ["<span class='k'>Self-Defense</span>", "합리적 믿음 + 필요한 정도의 무력(비례). 치명적 무력은 상대가 치명적 무력을 쓸 것 같을 때만. 먼저 공격한 자는 원칙 불가(물러난 뒤 재공격은 달라짐). <b>Defense of Others</b>: 다수설은 합리적 믿음 기준"],
              ["<span class='k'>Defense of Property</span>", "요청 먼저 → 합리적 무력. <b>치명적 무력·함정(spring gun) 절대 불가</b> — Katko v. Briney. 자신의 생명이 위험하면 정당방위 우선"],
              ["<span class='k'>Necessity</span>", "<b>Public</b>(공공의 이익) = 절대적 항변, 손해배상 없음 · <b>Private</b>(자기 보호) = 침입은 위법 아님, 그러나 <b>실제 손해는 배상</b>(Vincent v. Lake Erie)"],
              ["<span class='k'>Shopkeeper’s Privilege</span>", "합리적 의심 + 합리적 시간·방식 + 정중한 구금 + 경찰 인계까지. 방식·시간이 비합리적이면 False Imprisonment"],
              ["<span class='k'>Discipline · Arrest</span>", "부모·교사는 합리적 범위의 징계. 경찰관: 중죄는 <b>합리적 믿음</b>, 경범죄는 실제 범행. 일반 시민: 중죄는 실제 범인 확인, 경범죄는 현장에서만"],
          ], ["18%", "82%"]))

P2 = page(2, 4, "LECTURE 3 · LECTURE 4", "과실 I · II — <em>Duty · Breach · 인과 · 배상 · 항변</em>",
          '<h2>제3강 · 과실 I — Duty &amp; Breach</h2>' +
          tbl(["항목", "내용"], [
              ["<span class='k'>4요건</span>", "Duty · Breach · Causation · Damages — 손해가 없으면 명목적 배상도 없음"],
              ["<span class='k'>Standard of Care</span>", "Reasonable Person(객관적 기준). 지능·성격은 불고려 · <b>정신 장애는 항변 불가</b> · 신체 장애는 감안 · 응급상황도 같은 기준"],
              ["<span class='k'>아동 · 전문가</span>", "아동 = 같은 나이·지능·경험의 합리적인 아이 (성인·전문가 활동이면 성인 기준). 전문가 = 같은 분야의 평범하고 유능한 구성원. 의사는 Informed Consent 별도. 업계 관행은 참고일 뿐"],
              ["<span class='k'>Palsgraf</span>", "Cardozo 다수의견(MBE 기준): 의무는 <b>예견 가능한 범위의 원고</b>에게만 — 위험 지대 밖이면 의무 없음. Andrews 소수: 인과관계 문제로 접근"],
              ["<span class='k'>Affirmative Duty</span>", "원칙: 구할 의무 없음(Yania v. Bigan). 예외: ① 특별한 관계(호텔·운송·상점·학교) ② 위험을 만든 경우 ③ 구조를 시작한 경우 ④ 법령. Tarasoff: 특정인 위험 예견 시 경고·보호"],
              ["<span class='k'>Landowner</span>", "Trespasser = 원칙 의무 없음(고의·무모한 위해 금지) · Licensee = <b>알고 있는 숨은 위험</b> 경고 · Invitee = 합리적 주의로 <b>조사</b>·경고 · 어린이 침입자 = Attractive Nuisance"],
              ["<span class='k'>Hand Formula</span>", "<b>B &lt; P × L</b>이면 과실 (B 비용 · P 확률 · L 손해) — United States v. Carroll Towing"],
              ["<span class='k'>Negligence Per Se</span>", "① 법령이 보호하는 <b>사람의 집단</b> ② 법령이 막는 <b>위험의 종류</b> ③ 인과관계 → Breach 증명 완료. 어길 수밖에 없었거나 준수가 더 큰 위험이면 정당화"],
              ["<span class='k'>Res Ipsa Loquitur</span>", "① 보통 과실 없이는 일어나지 않는 사고 ② 피고의 <b>배타적 통제</b> ③ 원고 과실 아님 — Byrne v. Boadle. 반박되면 추정이 깨짐"],
          ], ["18%", "82%"]) +
          '<h2>제4강 · 과실 II — 인과관계 · 손해배상 · 항변</h2>' +
          tbl(["항목", "내용"], [
              ["<span class='k'>Actual Cause</span>", "But-For Test → 원인이 여럿이면 Substantial Factor Test"],
              ["<span class='k'>Alternative Liability</span>", "모두 과실 + 원인 특정 불가 → 입증책임 전환 (Summers v. Tice). Sindell v. Abbott: Market Share Liability"],
              ["<span class='k'>Proximate Cause</span>", "<b>위험의 범위</b>와 예견 가능성 — 손해의 <b>종류</b>가 예견되면 책임(발생 방식이 달라도). 손해 종류 자체가 예상 밖이면 책임 없음"],
              ["<span class='k'>Eggshell Skull</span>", "약한 체질 이유로 배상액 감액 불가"],
              ["<span class='k'>Intervening Cause</span>", "예견되는 개입(구조·의료사고·후속 사고) = 책임 유지 / 예견 불가한 개입(제3자 범죄·천재지변) = <b>Superseding Cause</b>, 책임 단절"],
              ["<span class='k'>Damages</span>", "Special(경제적) · General(비경제적) · <b>Punitive는 무모한 행위에만</b>(단순 과실 불가) · Mitigation(경감 의무) · <b>Collateral Source Rule</b>(보험금 공제 안 함)"],
              ["<span class='k'>NIED</span>", "Zone of Danger(위험 지대 안) 또는 Bystander(밀접한 가족 · 현장에서 동시 목격 · 심각한 고통). 나중에 안 경우 불성립"],
              ["<span class='k'>Contributory Negligence</span>", "조금이라도 과실 있으면 전액 불가(완전 항변) · Last Clear Chance: 피고에게 마지막 회피 기회가 있었다면 항변 불가"],
              ["<span class='k'>Comparative</span>", "Pure = 남은 비율만큼 배상 / Modified = 원고 과실 50% 이하일 때만(50% 포함 여부는 주마다)"],
              ["<span class='k'>Assumption of Risk</span>", "위험을 실제로 알고 + 자발적으로 감수(Express / Implied). 합리적이지 않은 감수는 비교과실로 흡수"],
          ], ["22%", "78%"]))

P3 = page(3, 4, "LECTURE 5", "엄격책임 &amp; <em>제조물책임</em>",
          '<h2>제5강 · Strict Liability &amp; Products Liability</h2>' +
          tbl(["항목", "내용"], [
              ["<span class='k'>Wild Animals</span>", "길들이지 않은 동물·위험한 습성 → <b>엄격책임</b>(과실 불요). 그 <b>위험한 습성</b>에서 나온 손해 · 남의 땅에 들어간 경우도 책임"],
              ["<span class='k'>Domestic Animals</span>", "원칙은 과실 → 주인이 <b>위험한 습성을 알았거나 알았어야</b> 하면 엄격책임 (<b>One-Bite Rule</b>). 가축이 남의 땅에 들어가 작물을 망가뜨리면 전통적으로 엄격책임"],
              ["<span class='k'>Abnormally Dangerous</span>", "6요소: ① 높은 위해 위험 ② 위험의 중대성 ③ 주의로 제거 불가 ④ 통상적 사용 아님 ⑤ 부적절한 장소 ⑥ 사회적 가치와 비교. 활동이 만든 <b>위험의 범위 안</b>의 손해 (Foster v. Preston Mill) · 운반은 부정 사례(Indiana Harbor Belt)"],
              ["<span class='k'>3대 청구원인</span>", "Strict Liability · Negligence · Breach of Warranty(UCC 상품성·특정 목적 적합성, 상인·Privity·고지 의무) — 배타적이지 않음"],
              ["<span class='k'>엄격책임 5요건</span>", "① <b>Commercial Supplier</b>(제조·도매·소매업자 — 개인 중고 판매는 해당 없음) ② 결함 ③ <b>판매 시점에 존재</b> ④ 인과관계 ⑤ 예견 가능한 사용. Privity 불요 · 과실은 증명 불요, 결함은 증명"],
              ["<span class='k'>Manufacturing Defect</span>", "설계에서 <b>벗어난</b> 제품(다른 물건·조립 불량·재료 불량). 과실 증명 불요 · 간접 증명(Escola v. Coca Cola)"],
              ["<span class='k'>Design Defect</span>", "설계 자체가 불합리하게 위험 — <b>Consumer Expectation</b>(소비자 기대 안전성) vs <b>Risk-Utility</b>(위험·유용성 형량, Barker v. Lull). 명백한 위험은 보통 결함 아님"],
              ["<span class='k'>Failure to Warn</span>", "알려지지 않은·예측 불가한 위험 · 경고는 이해 쉽고 눈에 띄어야 · <b>Learned Intermediary</b>(전문의약품은 의사에게 경고로 충분) · 새로운 위험은 경고 갱신"],
              ["<span class='k'>Defenses</span>", "Comparative Fault(제조상 결함에서는 제한적) · Assumption of Risk · <b>Misuse</b>(예측 가능한 오용은 제조업자 책임, 기이한 사용은 항변) · State of the Art"],
          ], ["21%", "79%"]) +
          box("출제 포인트", "제품이 나오면 <b>① 상업적 판매자인가 → ② 어떤 결함 유형인가(제조상 · 설계상 · 경고) → ③ 과실인가 결함인가</b> 순서로 봅니다.", "") +
          box("자주 틀리는 함정", "개인의 중고 판매는 Strict Liability 대상이 아닙니다(과실은 별개). 원고는 제조업자의 과실을 증명할 필요가 없지만 <b>결함</b>은 증명해야 합니다. 유통업자도 책임을 집니다.", "amber"))

P4 = page(4, 4, "LECTURE 6 · MBE STRATEGY", "명예훼손 · 사생활 · 사용자책임 &amp; <em>MBE 실전 전략</em>",
          '<h2>제6강 · Defamation · Privacy · Nuisance · Vicarious Liability</h2>' +
          tbl(["항목", "내용"], [
              ["<span class='k'>Defamation 4요건</span>", "① 명예를 훼손하는 <b>사실</b>의 진술(의견·과장 아님) ② 원고 지칭 ③ Publication ④ Damages. Libel은 손해 추정 · Slander는 특별 손해. <b>Slander Per Se 4종</b>: 범죄 · 옮을 병 · 직업·사업 · 부정한 관계"],
              ["<span class='k'>Constitutional Limits</span>", "Public Official·Public Figure → <b>Actual Malice</b>(허위 인식 또는 진실의 무모한 무시, NYT v. Sullivan). Private Figure → 과실만으로 실제 손해(Gertz), 징벌·추정 손해는 Actual Malice. 사적 문제는 Dun &amp; Bradstreet"],
              ["<span class='k'>Defamation 항변</span>", "Truth(완전 항변) · Consent · 절대적 특권(입법·사법·행정 통신·배우자) · 조건부 특권(공동 이익·공정 보도 — 악의 시 깨짐)"],
              ["<span class='k'>Privacy 4유형</span>", "<b>Intrusion</b>(침입 — 공개 불요, Hamberger v. Eastman) · <b>Appropriation</b>(성명·초상 도용 — Pavesich, Midler v. Ford) · <b>False Light</b>(허위 공표 — 공인은 Actual Malice) · <b>Public Disclosure</b>(사적 사실 공개 — Newsworthiness 항변)"],
              ["<span class='k'>Nuisance</span>", "Private = 특정인의 토지 사용을 실질적·비합리적으로 방해 · Public = 불특정 다수의 공통 권리(검찰 또는 특별 손해를 입은 개인). Boomer v. Atlantic Cement(영구적 손해배상) · Spur Industries v. Del Webb(Coming to the Nuisance)"],
              ["<span class='k'>Vicarious Liability</span>", "Respondeat Superior — 업무 범위 안이면 사용자 책임. <b>Frolic</b>(사적 일탈) = 사용자 책임 없음 · <b>Detour</b>(우회) = 책임 있음. Independent Contractor는 원칙 불책(위험한 활동 등 예외)"],
              ["<span class='k'>Joint &amp; Several</span>", "원고는 누구에게라도 전부 청구 · <b>Contribution</b> = 과실 비율로 분담 · <b>Indemnity</b> = 전액 이전(책임의 근거가 다를 때). 화해 금액 공제는 Pro Tanto / Pro Rata"],
          ], ["20%", "80%"]) +
          '<h2>MBE 3초 오답 소거 루틴</h2>' +
          tbl(["단계", "할 일"], [
              ["① 질문 먼저", "문제의 마지막 질문을 먼저 읽는다 — 무엇을 묻는가에 따라 요건이 달라진다"],
              ["② 주인공 정하기", "원고·피고가 누구인지, 그 관계가 무엇인지 확인"],
              ["③ 키워드 하나", "Intent · Consent · Foreseeability · Strict Liability — 그 문제가 파고드는 요건"],
              ["④ 극단 표현 삭제", "항상 · 절대 · 반드시 같은 표현은 오답인 경우가 많다"],
              ["⑤ 예외 확인", "남은 두 개 중 예외 조항에 해당하는지 확인"],
          ], ["20%", "80%"]) +
          box("시험 전날 마지막 5줄", "① 고의 = Purpose 또는 Substantial Certainty ② Transferred Intent는 5가지에만( IIED 제외) ③ 과실 = Duty · Breach · Causation · Damages, 손해 없으면 불성립 ④ 엄격책임 = 상업적 공급자 + 결함(제조상 · 설계상 · 경고) ⑤ 공인 명예훼손 = Actual Malice, 사인 = 과실.", "green"))

html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>미국 변호사시험 Torts 6강 — 전 범위 치트시트</title>
<style>{CSS.replace("%s", FONT)}</style></head><body>{P1}{P2}{P3}{P4}</body></html>"""
TMP_HTML.write_text(html, encoding="utf-8")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_context(viewport={"width": 1240, "height": 1754}).new_page()
    pg.goto(TMP_HTML.as_uri())
    pg.wait_for_timeout(700)
    pg.pdf(path=str(OUT), format="A4", print_background=True,
           margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}, prefer_css_page_size=True)
    b.close()
print(f"pdf/torts-cheatsheet.pdf  {OUT.stat().st_size/1024:.0f} KB")
