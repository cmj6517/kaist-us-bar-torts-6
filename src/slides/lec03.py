# -*- coding: utf-8 -*-
"""제3강 — 과실 불법행위 I: 주의의무(Duty)와 위반(Breach)"""
from slide_kit import *

COVER = {
    "h1": "과실 불법행위 I<br><em>Duty &amp; Breach</em>",
    "sub": "미국 변호사시험(MBE) Torts · 제3강<br>주의의무의 기준 · 예견 가능성(Palsgraf) · 부작위 의무 · 토지 점유자 · Hand Formula · Res Ipsa Loquitur",
    "visual": cover_visual("과실의 앞 두 요건", [
        ("01", "Standard", "Reasonable Person 기준"),
        ("02", "Palsgraf", "예견 가능한 원고에게만 의무"),
        ("03", "부작위·점유자", "No Duty to Rescue와 예외"),
        ("04", "Breach 입증", "Hand Formula · Per Se · Res Ipsa"),
    ], sub="6강 · 약 60분 · 72장"),
}

SLIDES = {
    "s02": dict(
        kicker="NEGLIGENCE · 과실의 4요건",
        title="Negligence 4요건 — <em>Duty · Breach · Causation · Damages</em>",
        lead="네 개가 <b>함께</b> 갖춰져야 성립합니다. 오늘은 앞의 두 요건, Duty와 Breach입니다.",
        body=flow([
            ("① Duty", "주의의무 — 누가 누구에게, 얼마나", "blue"),
            ("② Breach", "그 의무를 다하지 않았다", "blue"),
            ("③ Causation", "실제 원인 + 법적 원인", "amber"),
            ("④ Damages", "손해 — 명목적 배상은 없음", "green"),
        ]) +
        mt(callout("tip", "MBE 지문의 순서", "피고에게 의무가 있는가 → 있다면 무엇을 해야 했는가 → 하지 않았는가 → 그것이 원고의 손해를 일으켰는가.", "padding:11px 15px;"), 14) +
        mt(grid([
            callout("warn", "과실에서는 손해가 필수", "손해가 없을 때 <b>명목적 배상(nominal damages)</b>은 인정되지 않습니다 — 고의 불법행위와 다른 점입니다.", "padding:11px 15px;"),
            callout("gate", "오늘의 두 요건", "Duty(제3강 전반) → Breach(제3강 후반: Learned Hand · Per Se · Res Ipsa)", "padding:11px 15px;"),
        ], 2), 12),
    ),
    "s03": dict(
        kicker="STANDARD OF CARE · 주의의무의 기준",
        title="Reasonable Person — <em>객관적 기준</em>, 정신 장애는 항변이 아니다",
        lead="같은 상황에서 <b>합리적인 사람</b>이라면 했을 주의를 다했는가를 봅니다.",
        body=table(
            ["쟁점", "Reasonable Person 기준"],
            [
                ["기준", "같은 상황에서 합리적인 사람이라면 했을 주의 — <b>객관적 기준</b>"],
                ["지능 · 성격", "지능이 낮다거나 성격이 급하다는 사정은 <b>고려되지 않음</b>"],
                ["정신 장애", "원칙적으로 <b>항변 불가</b> — 합리적인 사람의 기준으로 판단"],
                ["신체 장애", "장애를 감안한 합리적인 사람의 기준을 적용"],
                ["응급상황", "같은 합리성 기준을 그대로 적용"],
            ], widths=["20%", "80%"], fs=14) +
        mt(callout("gate", "MBE 함정", "<b>정신 장애는 항변이 되지 않습니다</b> — 고의 불법행위에서 정신능력을 따지지 않는 것(McGuire v. Almy)과 나란히 기억하세요.", "padding:11px 15px;"), 13),
    ),
    "s04": dict(
        kicker="CHILDREN & PROFESSIONALS · 특별한 기준",
        title="아동과 전문가 — <em>별도의 Standard of Care</em>",
        lead="두 부류만 기준이 다릅니다. 그리고 관행은 기준을 <b>대체하지 못합니다</b>.",
        body=grid([
            box("어린이 — 합리적인 아이 기준", ["같은 나이 · 지능 · 경험을 가진 합리적인 아이", "성인의 기준을 그대로 적용하지 않음", "<b>예외</b>: 성인·전문가 활동(보트 운전 등)이면 성인 기준"], "blue"),
            box("전문가 — 같은 분야의 평균 기준", ["같은 분야의 평범하고 유능한 구성원의 기술과 지식", "의사는 <b>Informed Consent</b>가 별도 쟁점", "업계 관행은 참고일 뿐 — 기준을 대체하지 않음"], "green"),
        ], 2) +
        mt(callout("gate", "MBE 함정", "'어린이니까 항상 어린이 기준'은 아닙니다 — <b>성인 활동</b>을 했는지 먼저 확인하세요.", "padding:11px 15px;"), 13),
    ),
    "s05": dict(
        kicker="PALSGRAF · 예견 가능성",
        title="Palsgraf v. Long Island Railroad — <em>Cardozo vs Andrews</em>",
        lead="의무는 <b>예견 가능한 범위</b>의 원고에게만 미칩니다.",
        body=strip("사실관계", "두 사람이 기차에 올라타다 넘어질 뻔 → 역무원이 밀어 올림 → 종이가방이 떨어져 폭발물이 터짐 → 멀리 있던 저울이 넘어져 원고가 다침") +
        mt(compare(
            "Cardozo — 다수의견 (MBE 기준)",
            ["의무는 <b>예견 가능한 범위</b>의 원고에게만 미침", "멀리 있던 원고는 위험 지대 밖 → 의무 없음", "질문: 이 원고가 예견 가능했는가"],
            "Andrews — 소수의견",
            ["인과관계의 문제로 접근", "원인이 있으면 책임, 인과의 범위는 배심원이 정함", "질문: 무엇이 원인이었는가"],
            lsub="MAJORITY", rsub="DISSENT"), 13) +
        mt(callout("gate", "MBE 함정", "이 사건은 <b>손해의 종류</b>가 예견되는지도 함께 묻습니다 — <b>원고의 범위</b>와 <b>손해의 범위</b>를 나눠 보세요.", "padding:11px 15px;"), 12),
    ),
    "s06": dict(
        kicker="AFFIRMATIVE DUTY · 부작위 의무",
        title="구할 의무는 있는가 — <em>원칙은 없다</em>, 예외 4가지",
        lead="어려움에 빠진 사람을 구하지 않았다고 책임을 지지 않습니다 — <b>Yania v. Bigan</b>.",
        body=cards([
            dict(n=1, t="특별한 관계", c="blue", d="호텔·운송인·상점·학교처럼 보호자적 지위 — 투숙객·승객·고객·학생을 보호할 의무"),
            dict(n=2, t="위험을 만든 경우", c="blue", d="피고가 위험을 만들었다면 구할 의무가 생깁니다"),
            dict(n=3, t="구조를 시작한 경우", c="blue", d="구조를 시작했다면 합리적으로 계속해야 합니다"),
            dict(n=4, t="법령이 부과한 경우", c="green", d="법령이 구할 의무를 정한 경우 — 그리고 Tarasoff의 경고 의무"),
        ], cols=4, minh=178) +
        mt(grid([
            callout("warn", "원칙", "부작위는 원칙적으로 책임이 없습니다 — 예외만 정확히 외웁니다.", "padding:11px 15px;"),
            callout("tip", "Tarasoff", "정신건강 전문가가 <b>특정인</b>에게 위험이 예견되면 <b>경고·보호 의무</b>가 인정되기도 합니다.", "padding:11px 15px;"),
        ], 2), 12),
    ),
    "s07": dict(
        kicker="LANDOWNER DUTIES · 토지 점유자의 의무",
        title="Trespasser · Licensee · Invitee — <em>세 유형</em>으로 나눕니다",
        lead="의무의 강도가 다릅니다. 유형을 가르는 것이 첫 질문입니다.",
        body=table(
            ["유형", "정의", "점유자의 의무"],
            [
                ["<b>Trespasser</b>", "허락 없는 무단 침입자", "원칙적으로 의무 없음 — <b>고의적·무모한</b> 위해만 금지 (위치를 알면서 위험을 고지하지 않으면 책임)"],
                ["<b>Licensee</b>", "허락받았지만 경제적 이익이 없는 사람 (사회적 손님)", "<b>알고 있는 숨은 위험</b>을 경고할 의무"],
                ["<b>Invitee</b>", "경제적 이익을 위해 초대된 사람 (고객)", "합리적인 주의로 <b>조사</b>하고 위험을 경고할 의무"],
            ], widths=["15%", "30%", "55%"], fs=13.8) +
        mt(callout("gate", "어린이 침입자", "<b>Attractive Nuisance</b> — 수영장·공사장처럼 어린이를 끌어들이는 인공 구조물이 있으면 별도의 주의의무가 생깁니다.", "padding:11px 15px;"), 13),
    ),
    "s08": dict(
        kicker="BREACH · Learned Hand Formula",
        title="Learned Hand Formula — <em>B &lt; P × L</em>이면 과실",
        lead="예방 비용이 <b>확률 × 손해</b>보다 작으면, 그 비용을 쓰지 않은 것이 과실입니다.",
        body=kpis([
            ("B", "Burden", "예방에 드는 비용", "blue"),
            ("P", "Probability", "사고가 날 확률", "blue"),
            ("L", "Loss", "사고가 나면 입을 손해", "blue"),
            ("B < P × L", "과실", "예방비용이 위험보다 작다", "green"),
        ], cols=4) +
        mt(compare(
            "적용 예 — 비용을 쓰지 않은 것이 과실",
            ["보트를 단단히 매는 비용은 작은데", "바람이 불면 떠내려가 충돌할 확률과 손해가 크다면", "→ 그 비용을 쓰지 않은 것이 과실"],
            "United States v. Carroll Towing (1947)",
            ["Learned Hand 판사의 공식", "Hand Formula는 정답이 아니라 <b>사고의 틀</b>", "위험의 유용성과 비용의 비교도 같은 맥락"],
            lsub="적용", rsub="출처"), 13) +
        mt(callout("gate", "MBE 함정", "공식을 외우기보다 <b>B · P · L이 각각 무엇인지</b>를 지문에서 찾아내는 것이 핵심입니다.", "padding:11px 15px;"), 12),
    ),
    "s09": dict(
        kicker="NEGLIGENCE PER SE · 법령 위반",
        title="Negligence Per Se — 법령이 <em>주의의무의 기준</em>이 된다",
        lead="요건 세 가지를 충족하면 <b>Breach는 증명된 것</b>이 됩니다.",
        body=steps([
            ("① 보호 범위 — 사람", "법령이 보호하려는 <b>사람의 집단</b>에 원고가 속하는가", "blue"),
            ("② 위험의 종류", "법령이 막으려는 <b>위험</b>에 이 사고가 해당하는가", "blue"),
            ("③ 인과관계", "법령 위반이 사고의 원인이 되었는가", "blue"),
            ("④ 효과 — Breach 증명 완료", "요건을 충족하면 Breach는 증명된 것", "green"),
        ], cols=2) +
        mt(callout("tip", "예시와 정당화 사유", "어린이 보호 제한속도 위반 → 어린이 사고는 요건 충족. 반대로 <b>노동자 안전</b>을 위한 법은 어린이 사고에 적용되지 않습니다. 법을 어길 수밖에 없었거나 준수가 더 큰 위험을 낳는 경우에는 정당화됩니다.", "padding:11px 15px;"), 13),
    ),
    "s10": dict(
        kicker="RES IPSA LOQUITUR · 사물이 스스로 말한다",
        title="Res Ipsa Loquitur — 정황만으로 <em>과실을 추정</em>한다",
        lead="요건은 세 가지. 특히 <b>배타적 통제</b>를 확인하세요.",
        body=cards([
            dict(n=1, t="과실 없이는 일어나지 않는 사고", c="blue", d="이런 사고는 보통 누군가의 과실이 있어야 일어납니다"),
            dict(n=2, t="배타적 통제", c="blue", d="피고가 <b>배타적으로 통제</b>하던 것에서 사고가 났습니다"),
            dict(n=3, t="원고의 과실 아님", c="green", d="원고 자신의 과실이 아닙니다"),
        ], cols=3, minh=160) +
        mt(callout("tip", "Byrne v. Boadle (1863)", "창고 위에서 밀가루 통이 떨어져 행인이 다쳤습니다. 법원은 통이 저절로 떨어졌겠느냐고 물었습니다.", "padding:11px 15px;"), 12) +
        mt(callout("gate", "MBE 함정", "피고가 <b>과실이 없었다는 것을 반박</b>하면 추정은 깨질 수 있습니다. 여러 명이 통제했으면 요건 충족이 어렵습니다.", "padding:11px 15px;"), 10),
    ),
    "s11": dict(
        kicker="MBE TRAPS · 제3강 핵심 함정",
        title="여섯 가지 함정 — 그리고 한 문제",
        lead="각 함정은 선택지 하나를 지워 줍니다.",
        body=table(
            ["MBE 함정", "내용"],
            [
                ["<b>정신 장애</b>", "과실의 항변이 되지 않음 — 합리적인 사람 기준"],
                ["<b>어린이</b>", "성인 활동을 했으면 성인의 기준을 적용"],
                ["<b>Palsgraf</b>", "Cardozo 다수의견이 기준 — 예견 가능한 원고에게만 의무"],
                ["<b>부작위</b>", "원칙적으로 책임 없음 — 예외 4가지만"],
                ["<b>Negligence Per Se</b>", "법령의 <b>보호 범위</b>와 <b>위험의 종류</b>를 확인"],
                ["<b>Res Ipsa Loquitur</b>", "배타적 통제가 필수 — 반박되면 추정이 깨짐"],
            ], widths=["24%", "76%"], fs=13.8) +
        mt(callout("ok", "미니 퀴즈", "상점 주인이 3시간 전에 미끄러진 바닥을 알았는데 표시를 하지 않았습니다 → 알고 있는 위험을 경고·제거하지 않았으므로 <b>Breach</b>.", "padding:11px 15px;"), 13),
    ),
    "s12": dict(
        kicker="SUMMARY · 제3강 정리 & 다음 강",
        title="제3강 정리 — <em>Duty</em>와 <em>Breach</em>의 도구들",
        lead="다음 강은 인과관계·손해배상·항변입니다.",
        body=cards([
            dict(n=1, t="4요건", c="blue", d="Duty · Breach · Causation · Damages — 손해는 필수"),
            dict(n=2, t="기준", c="blue", d="Reasonable Person — 아동·전문가는 별도 기준"),
            dict(n=3, t="Palsgraf", c="blue", d="예견 가능한 원고에게만 의무 — Cardozo"),
            dict(n=4, t="Breach 입증", c="green", d="Hand Formula · Negligence Per Se · Res Ipsa Loquitur"),
        ], cols=4, minh=170) +
        mt(callout("tip", "다음 제4강", "<b>과실 II — 인과관계·손해배상·항변.</b> Actual Cause, Proximate Cause, Eggshell Skull Rule, NIED, Contributory · Comparative Negligence, Assumption of Risk를 다룹니다.", "padding:11px 16px;"), 14) +
        mt(strip("오늘의 한 줄", "Duty는 <b>관계</b>에서, Breach는 <b>비용과 위험의 비교</b>에서 나옵니다."), 11),
    ),
}
