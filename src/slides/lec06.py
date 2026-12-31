# -*- coding: utf-8 -*-
"""제6강 — 명예훼손·사생활·사용자책임 & MBE 실전 전략"""
from slide_kit import *

COVER = {
    "h1": "명예훼손 · 사생활<br>&amp; <em>MBE 실전 전략</em>",
    "sub": "미국 변호사시험(MBE) Torts · 제6강<br>Defamation · Constitutional Limits · Privacy 4유형 · Nuisance · Vicarious Liability · Joint &amp; Several · 3초 루틴 · 치트시트",
    "visual": cover_visual("마지막 영역과 총정리", [
        ("01", "Defamation", "요건 4 + Actual Malice"),
        ("02", "Privacy", "Intrusion · Appropriation · False Light · Disclosure"),
        ("03", "Nuisance · 책임의 확장", "Respondeat Superior · Joint & Several"),
        ("04", "MBE 전략", "3초 오답 소거 · 전 범위 치트시트"),
    ], sub="6강 · 약 60분 · 72장"),
}

SLIDES = {
    "s02": dict(
        kicker="DEFAMATION · 명예훼손 4요건",
        title="Defamation — <em>Libel vs Slander</em>, 그리고 Slander Per Se 4종",
        lead="공통법 요건은 네 가지입니다. 그다음 Libel과 Slander를 나눕니다.",
        body=flow([
            ("① Defamatory", "명예를 훼손하는 <b>사실</b>의 진술 — 의견·과장은 아님", "blue"),
            ("② Of &amp; concerning 원고", "이름 없이도 주변에서 알 수 있으면 충분", "blue"),
            ("③ Publication", "제3자에게 전달", "blue"),
            ("④ Damages", "Libel은 추정 · Slander는 특별 손해", "green"),
        ]) +
        mt(strip("Slander Per Se — 특별 손해 없이 인정되는 4가지", "<b>범죄</b>(중대한 범죄) · <b>옮을 병</b> · <b>직업·사업</b>에 관한 말 · <b>부정한 관계</b>에 관한 말"), 13) +
        mt(callout("gate", "MBE 함정", "의견과 사실의 구별 — 맥락상 <b>사실로 읽힐 수 있으면</b> 의견이라고 면책되지 않습니다.", "padding:11px 15px;"), 12),
    ),
    "s03": dict(
        kicker="CONSTITUTIONAL LIMITS · Actual Malice와 Gertz",
        title="헌법적 제한 — <em>공인</em>은 Actual Malice, <em>사인</em>은 과실",
        lead="수정 제1조가 명예훼손 책임을 제한합니다. 원고의 지위가 기준을 가릅니다.",
        body=table(
            ["원고의 지위", "요구되는 기준", "내용"],
            [
                ["<b>Public Official</b> — 공직자", "Actual Malice", "NYT v. Sullivan (1964): 허위임을 알았거나 진실을 <b>무모하게 무시</b>"],
                ["<b>Public Figure</b> — 공인", "Actual Malice", "같은 기준 — 공적 관심사에 대한 발언"],
                ["<b>Private Figure</b> — 사인", "과실만으로 충분", "Gertz v. Robert Welch (1974): 실제 손해는 과실만으로 배상 — 징벌·추정 손해는 Actual Malice"],
                ["<b>사적 문제 (private concern)</b>", "—", "Dun & Bradstreet (1985): 사적 문제라면 Actual Malice 없이도 징벌적 배상 가능"],
            ], widths=["22%", "20%", "58%"], fs=13.5) +
        mt(callout("tip", "Actual Malice란", "<b>허위임을 알았거나</b>, 진실을 <b>무모하게 무시</b>한 것 — 단순한 과실과 구별됩니다.", "padding:11px 15px;"), 13),
    ),
    "s04": dict(
        kicker="DEFENSES · 명예훼손의 항변",
        title="항변 — <em>Truth · Consent · 절대적 특권 · 조건부 특권</em>",
        lead="진실은 완전한 항변입니다. 특권은 두 종류로 나눕니다.",
        body=cards([
            dict(n=1, t="Truth — 진실", c="green", d="진실은 완전한 항변입니다", foot="완전 항변"),
            dict(n=2, t="Consent — 동의", c="blue", d="동의한 범위 안에서는 책임이 없습니다", foot="동의"),
            dict(n=3, t="절대적 특권", c="blue", d="입법부 발언 · 사법 절차의 진술 · 행정기관 통신 · 배우자 간 대화", foot="Absolute"),
            dict(n=4, t="조건부 특권", c="amber", d="공동의 이익을 위한 진술 · 보도 기관의 공정한 보도 — <b>악의가 있으면 깨짐</b>", foot="Qualified"),
        ], cols=4, minh=176) +
        mt(callout("gate", "풀이 순서", "① 사실에 관한 진술인가 → ② 원고의 지위(공인·사인) → ③ 특권이 있는가 → ④ 악의가 있는가.", "padding:11px 15px;"), 13),
    ),
    "s05": dict(
        kicker="PRIVACY · 사생활 침해 4유형",
        title="Privacy — <em>Intrusion · Appropriation · False Light · Public Disclosure</em>",
        lead="네 유형은 요구하는 요소가 서로 다릅니다 — 유형을 가르는 질문이 다릅니다.",
        body=table(
            ["유형", "내용", "대표 사례 · 항변"],
            [
                ["<b>Intrusion</b>", "사적인 공간·대화에 부당한 침입 — <b>공개는 필요 없음</b>", "Hamberger v. Eastman (1964)"],
                ["<b>Appropriation</b>", "상업적 이익을 위해 타인의 성명·초상을 허락 없이 사용", "Pavesich (1905) · Midler v. Ford — 목소리도 인정"],
                ["<b>False Light</b>", "허위의 공표 — 공인에 대해서는 Actual Malice", "Time, Inc. v. Hill (1967)"],
                ["<b>Public Disclosure</b>", "사적 사실의 공개 — <b>Newsworthiness</b>가 항변", "Sidis v. F-R Publishing (1940)"],
            ], widths=["18%", "48%", "34%"], fs=13.5) +
        mt(callout("gate", "MBE 함정", "<b>Intrusion</b>은 공개가 필요 없고, <b>Public Disclosure</b>는 공개가 핵심입니다.", "padding:11px 15px;"), 13),
    ),
    "s06": dict(
        kicker="NUISANCE · 방해",
        title="Nuisance — <em>Private vs Public</em>과 구제수단",
        lead="토지의 사용과 향유를 방해하는 것입니다.",
        body=compare(
            "Private Nuisance",
            ["특정인의 토지 사용을 <b>실질적·비합리적</b>으로 방해", "기준: 실질적인 방해인가 + 비합리적인가"],
            "Public Nuisance",
            ["불특정 다수의 <b>공통된 권리</b>를 방해", "검찰이 제소, 또는 <b>특별한 손해</b>를 입은 개인이 제소"],
            lsub="PRIVATE", rsub="PUBLIC") +
        mt(grid([
            box("Boomer v. Atlantic Cement (1970)", ["금지명령 대신 <b>영구적 손해배상</b>을 명함"], "blue"),
            box("Spur Industries v. Del Webb (1972)", ["먼저 있던 축사를 나중에 온 주택가 때문에 이전 — 비용은 주택 개발자 부담", "이것이 <b>Coming to the Nuisance</b>"], "amber"),
        ], 2), 12) +
        mt(strip("구제수단", "금지명령(injunction)과 손해배상 — 법원은 형량으로 둘 중 하나 또는 둘 다를 고릅니다."), 11),
    ),
    "s07": dict(
        kicker="VICARIOUS LIABILITY · 사용자 책임",
        title="Respondeat Superior — <em>업무 범위</em> 안이면 사용자가 책임진다",
        lead="업무 범위인지는 성격 · 시간과 장소 · 사용자의 이익으로 판단합니다.",
        body=compare(
            "Frolic — 사적인 일탈",
            ["업무에서 완전히 벗어난 사적 행위", "사용자 책임 <b>없음</b>"],
            "Detour — 우회",
            ["업무로 돌아가는 길의 잠깐 개인 볼일", "사용자 책임 <b>있음</b>"],
            lsub="FROLIC", rsub="DETOUR") +
        mt(strip("업무 범위 판단", "고용된 업무의 성격 · 시간과 장소 · 사용자의 이익을 위한 것인가"), 13) +
        mt(callout("gate", "MBE 함정", "<b>Independent Contractor</b>에 대해서는 원칙적으로 책임이 없습니다 — 위험한 활동을 맡긴 경우처럼 예외가 있습니다.", "padding:11px 15px;"), 12),
    ),
    "s08": dict(
        kicker="JOINT &amp; SEVERAL · 공동 책임",
        title="Joint &amp; Several Liability — <em>Contribution</em> vs <em>Indemnity</em>",
        lead="원고는 누구에게라도 전부를 청구할 수 있고, 내부에서 분담합니다.",
        body=cards([
            dict(n=1, t="Joint &amp; Several Liability", c="blue", d="여러 사람이 함께 손해를 일으키면 원고는 <b>누구에게라도 전부</b>를 청구", foot="연대책임"),
            dict(n=2, t="Contribution — 구상", c="blue", d="공동 불법행위자 사이의 분담 — 현대에는 <b>과실 비율</b>에 따라", foot="분담"),
            dict(n=3, t="Indemnity — 면책", c="green", d="전액을 다른 사람에게 넘김 — <b>책임의 근거가 다를 때</b>(사용자 책임 등)", foot="전액 이전"),
        ], cols=3, minh=176) +
        mt(callout("gate", "MBE 함정", "연대책임에서는 일부 피고와 화해해도 다른 피고에게 <b>나머지</b>를 청구할 수 있습니다. 화해 금액의 공제 방식(Pro Tanto · Pro Rata)은 주마다 다릅니다.", "padding:11px 15px;"), 13),
    ),
    "s09": dict(
        kicker="MBE STRATEGY · 3초 오답 소거 루틴",
        title="3초 루틴 — <em>질문 → 주인공 → 키워드 → 극단어 → 예외</em>",
        lead="문제를 많이 풀기보다 이 순서대로 푸는 연습이 점수를 올립니다.",
        body=steps([
            ("① 질문 먼저", "문제의 마지막 질문을 먼저 읽는다 — 무엇을 묻는가에 따라 요건이 달라진다", "blue"),
            ("② 주인공 정하기", "원고와 피고가 누구인지, 그 관계가 무엇인지 확인", "blue"),
            ("③ 키워드 하나", "Intent · Consent · Foreseeability · Strict Liability — 그 문제가 파고드는 요건", "blue"),
            ("④ 극단 표현 삭제", "항상 · 절대 · 반드시 같은 표현은 오답인 경우가 많다", "amber"),
            ("⑤ 예외 확인", "남은 두 개 중 예외 조항에 해당하는지 확인", "green"),
        ], cols=3),
    ),
    "s10": dict(
        kicker="CHEAT SHEET · 전 범위 한 장 요약",
        title="전 범위 치트시트 — <em>6강을 한 장으로</em>",
        lead="시험 전날 다시 보는 한 장입니다.",
        body=table(
            ["강", "핵심 한 줄", "키워드"],
            [
                ["<b>1강</b>", "고의 = Purpose 또는 Substantial Certainty · Transferred Intent는 5가지에만", "Battery · Assault · False Imprisonment · IIED"],
                ["<b>2강</b>", "재산 침해 3가지 + 항변 5가지 — 실수는 항변 불가", "Trespass · Conversion · Consent · Self-Defense · Necessity · Shopkeeper"],
                ["<b>3강</b>", "Duty는 관계에서, Breach는 비용과 위험의 비교에서", "Reasonable Person · Palsgraf · Hand Formula · Per Se · Res Ipsa"],
                ["<b>4강</b>", "인과는 사실 → 법률 · 배상은 손해의 종류 · 항변은 어느 주인가", "But-For · Proximate · Eggshell · NIED · Comparative · Assumption of Risk"],
                ["<b>5강</b>", "엄격책임은 상업적 공급자와 결함에서 시작", "Wild/Domestic · 6요소 · 3원인 · 제조상/설계상/경고"],
                ["<b>6강</b>", "공인은 Actual Malice, 사인은 과실 · 사생활 4유형", "Slander Per Se · Gertz · Privacy · Nuisance · Respondeat Superior"],
            ], widths=["7%", "43%", "50%"], fs=12.8) +
        mt(callout("tip", "치트시트 PDF", "이 슬라이드의 내용을 <b>pdf/torts-cheatsheet.pdf</b>로 따로 내려받을 수 있습니다.", "padding:11px 15px;"), 12),
    ),
    "s11": dict(
        kicker="MBE PRACTICE · 실전 예제",
        title="실전 예제 세 가지 — <em>Necessity · Actual Malice · 사용자 책임</em>",
        lead="각 문제에서 먼저 적용할 법리를 골라 보세요.",
        body=cards([
            dict(n=1, t="Q1. 불을 끄려고 뿌린 물", c="blue", d="A가 B의 집에 불이 난 것을 보고 물을 끼얹어 껐지만, 그 물로 B의 비싼 그림이 망가졌습니다. A는 책임을 질까요?", foot="정답: 사적 필요 — 불법행위 책임은 면제, 실제 손해는 배상"),
            dict(n=2, t="Q2. 공인에 대한 허위 보도", c="amber", d="신문이 공인 A에 대해 허위 사실을 보도했습니다. 신문이 진실이라고 합리적으로 믿었고 확인도 충분히 했다면?", foot="정답: 책임 없음 — 공인에게는 Actual Malice가 필요"),
            dict(n=3, t="Q3. 배달원의 고의 행위", c="green", d="회사의 배달원이 배달 도중 고의로 경쟁사 간판을 망가뜨렸습니다. 회사는 책임을 질까요?", foot="정답: 업무와 밀접한 관련이 있는 고의 행위라면 사용자 책임 인정 가능"),
        ], 3, minh=200),
    ),
    "s12": dict(
        kicker="FINALE · 6강 마무리",
        title="6강을 마치며 — <em>Torts 전체 지도</em>와 세 가지 약속",
        lead="모든 문제는 요건에서 출발하고, 예외에서 갈립니다.",
        body=cards([
            dict(n=1, t="고의", c="blue", d="<b>Purpose</b> 또는 <b>Substantial Certainty</b>"),
            dict(n=2, t="과실", c="blue", d="<b>Duty · Breach · Causation · Damages</b> 네 요건"),
            dict(n=3, t="엄격책임", c="blue", d="<b>상업적 공급자</b>와 <b>결함</b>에서 시작"),
        ], cols=3, minh=130) +
        mt(strip("Torts 전체 지도", "고의 불법행위 → 과실 → 엄격책임·제조물 → 명예훼손·사생활 → 사용자 책임·공동 책임"), 12) +
        mt(callout("tip", "마무리", "치트시트 PDF와 각 강의 슬라이드 PDF를 함께 보고 실제 기출로 연습하시길 권합니다. 긴 시간 함께해 주셔서 감사합니다 — <b>KAIST 창업원 최명재</b>.", "padding:11px 16px;"), 12),
    ),
}
