# -*- coding: utf-8 -*-
"""제1강 — Torts의 큰 그림 & 고의 불법행위 I (신체)"""
from slide_kit import *

COVER = {
    "h1": "Torts의 큰 그림<br>&amp; <em>고의 불법행위 I</em>",
    "sub": "미국 변호사시험(MBE) Torts · 제1강<br>신체에 대한 고의 불법행위 — Battery · Assault · False Imprisonment · IIED",
    "visual": cover_visual("Torts · 불법행위법", [
        ("01", "Torts란", "계약·형사와의 차이 — 배상이 중심"),
        ("02", "4대 영역", "고의 · 과실 · 엄격책임 · 명예훼손"),
        ("03", "Intent", "Purpose · Substantial Certainty"),
        ("04", "고의 불법행위", "Battery · Assault · FI · IIED"),
    ], sub="6강 · 약 60분 · 72장"),
}

SLIDES = {
    "s02": dict(
        kicker="WHAT IS A TORT · Torts의 정의",
        title="Torts란 무엇인가 — <em>Contract · Criminal</em>과의 구분",
        lead="Tort는 계약과 무관하게 <b>법이 정해 둔 의무</b>를 어기면 생기는 민사 책임입니다.",
        body=table(
            ["구분", "Contract 계약", "Criminal 형사", "Tort 불법행위"],
            [
                ["근거", "당사자가 스스로 약속한 내용", "사회 전체를 해친 범죄", "법이 정해 둔 의무 — <b>계약 없이도</b>"],
                ["쟁점", "약속을 지켰는가", "유죄인가 — 국가가 처벌", "누가 누구에게 <b>손해를 배상</b>하는가"],
                ["구제", "계약상 손해배상", "형벌 · 구금", "손해배상 · 금지명령"],
                ["목적", "약속의 이행", "응보 · 억제", "손해의 전가 · 사고 예방"],
            ], widths=["10%", "27%", "24%", "39%"], fs=13.8) +
        mt(grid([
            callout("tip", "질문", "Torts 문제는 언제나 <b>누가 · 누구에게 · 무엇 때문에 · 얼마를</b> 묻습니다.", "padding:11px 15px;"),
            callout("warn", "Criminal과의 차이", "<b>형벌이 아니라 배상</b>이라는 점이 결정적입니다.", "padding:11px 15px;"),
        ], 2), 13),
    ),
    "s03": dict(
        kicker="MAP · Torts 4대 영역 지도",
        title="Torts의 지도 — <em>고의 · 과실 · 엄격책임 · 명예훼손</em>",
        lead="여섯 강의 순서가 그대로 이 지도입니다. <b>과실</b>이 MBE에서 가장 큰 비중을 차지합니다.",
        body=cards([
            dict(n=1, t="Intentional Torts", c="blue", d="고의 불법행위 — Battery · Assault · False Imprisonment · IIED, 그리고 Trespass · Conversion", foot="제1강 · 제2강"),
            dict(n=2, t="Negligence", c="blue", d="과실 — Duty · Breach · Causation · Damages. <b>MBE 최대 비중</b>", foot="제3강 · 제4강"),
            dict(n=3, t="Strict Liability", c="amber", d="엄격책임 — 야생동물 · 위험한 활동 · 제조물 책임", foot="제5강"),
            dict(n=4, t="Defamation · Privacy", c="green", d="명예훼손 · 사생활 — 헌법적 제한과 사생활 침해 4유형", foot="제6강"),
        ], cols=4, minh=178) +
        mt(callout("gate", "배점 지도", "MBE Torts는 <b>과실(Negligence)</b>과 <b>고의 불법행위</b>에서 가장 많이 출제됩니다. 사용자 책임·공동 책임은 제6강에서 함께 묶습니다.", "padding:11px 16px;"), 14) +
        mt(strip("6강 순서", "제1강 고의 I(신체) → 제2강 고의 II(재산·항변) → 제3강 과실 I(Duty·Breach) → 제4강 과실 II(인과·배상·항변) → 제5강 엄격책임·제조물 → 제6강 명예훼손·사생활·사용자 책임·총정리"), 12),
    ),
    "s04": dict(
        kicker="INTENT · 고의의 정의",
        title="Intent — 목적(Purpose) 또는 <em>거의 확실(Substantial Certainty)</em>",
        lead="고의는 '나쁜 마음'이 아닙니다. 두 가지 중 <b>하나만</b> 있으면 됩니다.",
        body=grid([
            box("① Purpose — 목적", ["그 결과를 일으키려는 <b>목적</b>이 있다", "예: 일부러 밀었다", "동기·이유는 따지지 않습니다 — 농담도 고의"], "blue"),
            box("② Substantial Certainty — 거의 확실", ["그 결과가 <b>거의 확실히</b> 일어난다는 것을 알고 있었다", "Garratt v. Dailey (1955): 5세 아이가 의자를 빼냄", "법원: 넘어질 것이 확실하다는 인식이 있었는지로 판단"], "blue"),
        ], 2) +
        mt(callout("warn", "Garratt v. Dailey의 교훈", "목적으로 뺀 것이 아니어도, <b>결과가 거의 확실하다는 것을 알았는지</b>가 고의를 가릅니다. 사건은 배심 판단으로 돌려보내졌습니다.", "padding:11px 16px;"), 13) +
        mt(callout("gate", "MBE 함정", "결과의 <b>속성</b>까지 의도할 필요는 없습니다. 찬 행위는 의도했고 다리가 망가질 것까지 몰라도 Battery입니다. <b>정신능력</b>도 따지지 않습니다 — McGuire v. Almy.", "padding:11px 16px;"), 10),
    ),
    "s05": dict(
        kicker="TRANSFERRED INTENT · 이전되는 고의",
        title="Transferred Intent — 의도는 <em>사람과 불법행위를 건너</em> 옮겨갑니다",
        lead="의도한 대상이 아니라도, 의도한 결과가 아니라도 고의가 성립합니다.",
        body=cards([
            dict(n=1, t="대상이 바뀜", c="blue", d="A를 위협하려고 던진 돌이 B에게 맞으면 → <b>A에 대한 Assault의 고의</b>가 <b>B에 대한 Battery</b>로 이전", foot="Talmage v. Smith"),
            dict(n=2, t="불법행위가 바뀜", c="blue", d="위협하려던 행위가 실제 접촉으로 이어지면 Assault의 고의가 Battery로 이전", foot="Scott v. Shepherd"),
            dict(n=3, t="적용되지 않음", c="red", d="<b>IIED</b>에는 Transferred Intent가 적용되지 않습니다", foot="MBE 함정"),
        ], 3, minh=176) +
        mt(strip("이동하는 5가지", "<b>Battery · Assault · False Imprisonment · Trespass to Land · Trespass to Chattels</b> — 이 다섯 사이에서만 의도가 이동합니다."), 13) +
        mt(callout("gate", "고의와 과실의 경계", "떠밀었는데 미끄러져 넘어졌다면? 고의가 아니라 <b>Negligence</b>의 문제입니다.", "padding:11px 15px;"), 12),
    ),
    "s06": dict(
        kicker="BATTERY · 신체 접촉",
        title="Battery — 해롭거나 모욕적인 <em>접촉</em>, 손해는 필요 없다",
        lead="요건은 세 가지. <b>손해가 없어도</b> 성립합니다.",
        body=flow([
            ("① 의도적 행위", "의도하여 행동 — Act", "blue"),
            ("② 해롭거나 모욕적 접촉", "신체 · 옷 · 들고 있는 물건", "blue"),
            ("③ 인과관계", "행위가 접촉을 일으킴", "green"),
        ]) +
        mt(grid([
            box("요건 밖의 것", ["손해는 필요 없음 — 접촉만으로 성립", "접촉은 <b>옷·소지품</b>까지 포함 (Fisher v. Carrousel)", "'모욕적'은 합리적인 감수성 기준"], "slate"),
            box("Vosburg v. Putney (1891)", ["교실에서 가볍게 찬 다리 → 썩어 들어간 결과", "의도는 <b>행위</b>에, 책임은 <b>결과 전체</b>에", "이것이 <b>Eggshell Skull Rule</b>"], "blue"),
        ], 2), 13) +
        mt(callout("gate", "MBE 함정", "<b>Recklessness</b>는 고의가 아닙니다. 고의 불법행위에는 Purpose 또는 Substantial Certainty만 있습니다.", "padding:11px 15px;"), 11),
    ),
    "s07": dict(
        kicker="ASSAULT · 접촉 없이도 성립",
        title="Assault — 곧 맞겠다는 <em>예상(Apprehension)</em>과 임박성",
        lead="접촉이 실제로 일어나면 <b>Battery</b>, 예상만 있으면 <b>Assault</b>. 둘 다 성립할 수도 있습니다.",
        body=grid([
            box("Assault의 요건", ["의도적 행위", "곧바로 해롭거나 모욕적인 접촉이 일어나리라는 <b>Apprehension — 예상</b>", "그것이 <b>임박(imminent)</b>할 것"], "blue"),
            box("Apprehension ≠ 겁먹음", ["'겁이 났다'가 아니라 <b>'곧 맞겠구나' 하고 예상</b>한 것", "겁을 먹지 않아도 예상했다면 성립", "접촉이 없었어도 성립"], "green"),
        ], 2) +
        mt(callout("warn", "말만으로는 부족", "조건부 위협, 또는 상대가 정말 할 수 있다고 믿을 만한 상황이면 충분합니다. 도끼를 휘두르자 손님이 피한 영국의 오래된 사례도 Assault입니다.", "padding:11px 15px;"), 12) +
        mt(callout("gate", "MBE 함정", "접촉이 <b>없었다</b>는 점과 <b>예상으로 충분</b>하다는 점을 구별하세요. 예상은 결과가 <b>임박</b>해야 합니다.", "padding:11px 15px;"), 10),
    ),
    "s08": dict(
        kicker="FALSE IMPRISONMENT · 구금",
        title="False Imprisonment — <em>의도적 구금</em>, 그리고 인식 또는 손해",
        lead="벽이 없어도 구금은 가능합니다. <b>인식 또는 손해</b>라는 요건을 잊지 마세요.",
        body=steps([
            ("① 의도적 행위", "고의로 사람을 가두려는 행위", "blue"),
            ("② 구금 — Confinement", "일정한 범위 안에 가둠: 물리적 장벽 · 위협 · 권위의 행사 · 탈출구 미고지", "blue"),
            ("③ 인과관계", "그 구금이 원고를 묶어 둠", "blue"),
            ("④ 인식 또는 손해", "원고가 구금을 <b>알았거나</b> 손해를 입었을 것", "green"),
        ], cols=2) +
        mt(callout("tip", "경계", "상식적으로 탈출할 수 있는 길이 있는데도 모르고 머문 것이라면 구금이 아닙니다. 합리적인 시간·방식으로 붙잡았는지도 문제입니다.", "padding:11px 15px;"), 12) +
        mt(callout("gate", "MBE 함정", "길을 가로막았지만 상대가 <b>전혀 모르고 지나갔다면</b> 그 시점에는 성립하지 않습니다.", "padding:11px 15px;"), 10),
    ),
    "s09": dict(
        kicker="IIED · 극단적·비인도적 행위",
        title="IIED — <em>Extreme &amp; Outrageous</em>, 그리고 Bystander 규칙",
        lead="신체 상해가 없어도 됩니다. 대신 행위의 정도와 고통의 크기가 엄격합니다.",
        body=cards([
            dict(n=1, t="Extreme & Outrageous", c="red", d="모든 도덕적 경계를 넘는 극단적·비인도적인 행위"),
            dict(n=2, t="Intent / Recklessness", c="blue", d="고통을 일으키려는 의도 또는 그럴 개연성을 알면서 무모하게"),
            dict(n=3, t="Causation", c="blue", d="그 행위가 정신적 고통을 일으킴"),
            dict(n=4, t="Severe Distress", c="green", d="심각한 정신적 고통 — 신체 상해는 필요 없음"),
        ], cols=4, minh=150) +
        mt(row([
            box("Bystander 규칙", ["원고가 그 자리에 <b>있었고</b>", "가족처럼 밀접한 관계 또는 직접 고통이 충분히 예견", "→ 제3자를 향한 행위로도 성립"], "blue"),
            box("그 자리에 없었다면", ["직접 겨냥된 <b>가족</b>에게만 적용", "공인이 희롱 삼아 제기하면 <b>Actual Malice</b> 필요 (Hustler v. Falwell)"], "amber"),
        ], 2), 13),
    ),
    "s10": dict(
        kicker="MBE TRAPS · 네 가지 고의 불법행위 비교",
        title="한눈에 비교 — <em>Battery · Assault · False Imprisonment · IIED</em>",
        lead="선택지를 가르는 것은 <b>접촉 · 예상 · 인식 · 극단성</b> 네 가지 키워드입니다.",
        body=table(
            ["불법행위", "핵심 요건", "MBE 함정"],
            [
                ["<b>Battery</b>", "의도적 행위 + 해롭거나 모욕적 접촉", "손해 불요 · 옷/소지품 접촉 포함 · <b>Recklessness는 고의 아님</b>"],
                ["<b>Assault</b>", "의도적 행위 + 임박한 접촉에 대한 <b>Apprehension</b>", "겁먹음이 아니라 <b>예상</b> · 접촉 없어도 성립 · 말만으로는 부족"],
                ["<b>False Imprisonment</b>", "의도적 구금 + <b>인식 또는 손해</b>", "탈출구를 알려주지 않음 · 알면서 남은 경우와 구별"],
                ["<b>IIED</b>", "극단적·비인도적 행위 + 심각한 정신적 고통", "말 한마디는 보통 Outrageous 아님 · Transferred Intent <b>불적용</b>"],
            ], widths=["18%", "36%", "46%"], fs=13.5) +
        mt(callout("gate", "손해의 범위", "<b>Eggshell Skull Rule</b>은 고의 불법행위에도 그대로 적용됩니다 — 예상보다 큰 손해도 가해자가 모두 부담합니다.", "padding:11px 16px;"), 13) +
        mt(strip("한 줄 정리", "Battery = <b>닿았다</b> · Assault = <b>곧 닿겠다고 예상했다</b> · False Imprisonment = <b>갇혔음을 알았다</b> · IIED = <b>도를 넘었다</b>"), 11),
    ),
    "s11": dict(
        kicker="MINI QUIZ · 요건으로 확인하기",
        title="미니 퀴즈 3문항 — <em>요건</em>을 정확히 아는가",
        lead="각 문제에서 어느 요건이 쟁점인지 먼저 찾아보세요.",
        body=cards([
            dict(n=1, t="Q1. 돌을 던졌는데 C에게 맞았다", c="blue", d="A가 B를 겨냥해 돌을 던졌는데 C의 팔에 맞았습니다. A의 C에 대한 책임은?", foot="정답: Battery — Transferred Intent"),
            dict(n=2, t="Q2. 말 한마디와 우울증", c="amber", d="A가 짓궂은 말로 B를 화나게 했을 뿐인데 B가 우울증에 빠졌습니다. IIED가 성립할까요?", foot="정답: 아님 — 말 한마디는 보통 Outrageous가 아님"),
            dict(n=3, t="Q3. 자동문이 닫힌 상점", c="green", d="B가 문이 닫힌 것을 모른 채 나가려 했고 직원이 문 앞에 서 있었습니다. False Imprisonment?", foot="정답: B가 구금을 인식하고 나가지 못했다면 성립 가능"),
        ], 3, minh=200),
    ),
    "s12": dict(
        kicker="SUMMARY · 제1강 정리 & 다음 강",
        title="제1강 정리 — <em>고의</em>는 목적 또는 거의 확실",
        lead="오늘의 다섯 가지를 소리 내어 한 번 써 보세요.",
        body=cards([
            dict(n=1, t="Tort의 본질", c="blue", d="계약과 무관하게 법이 정한 의무 위반 — <b>배상</b>이 중심"),
            dict(n=2, t="Intent", c="blue", d="<b>Purpose</b> 또는 <b>Substantial Certainty</b> — 정신능력은 따지지 않음"),
            dict(n=3, t="Transferred Intent", c="blue", d="5가지 고의 불법행위 사이에서만 이동 — <b>IIED 제외</b>"),
            dict(n=4, t="신체 침해 4종", c="green", d="Battery · Assault · False Imprisonment · IIED — 요건으로 구별"),
        ], cols=4, minh=160) +
        mt(callout("tip", "다음 제2강", "<b>재산에 대한 고의 불법행위</b>(Trespass to Land · Trespass to Chattels · Conversion)와 <b>항변사유</b>(Consent · Self-Defense · Defense of Property · Necessity · Shopkeeper's Privilege)를 다룹니다.", "padding:11px 16px;"), 14) +
        mt(strip("오늘의 한 줄", "고의 불법행위는 <b>결과가 아니라 의도</b>에서 출발하고, <b>손해의 크기</b>는 가해자가 전부 부담합니다."), 11),
    ),
}
