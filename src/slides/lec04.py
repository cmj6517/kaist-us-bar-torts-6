# -*- coding: utf-8 -*-
"""제4강 — 과실 불법행위 II: 인과관계·손해배상·항변"""
from slide_kit import *

COVER = {
    "h1": "과실 불법행위 II<br><em>인과 · 배상 · 항변</em>",
    "sub": "미국 변호사시험(MBE) Torts · 제4강<br>Actual Cause · Proximate Cause · Eggshell Skull · Damages · NIED · Contributory / Comparative · Assumption of Risk",
    "visual": cover_visual("과실의 나머지 절반", [
        ("01", "Actual Cause", "But-For · Substantial Factor"),
        ("02", "Proximate Cause", "예견 가능성 · 위험의 범위"),
        ("03", "Damages · NIED", "배상의 범위와 정신적 고통"),
        ("04", "항변", "Contributory · Comparative · Risk"),
    ], sub="6강 · 약 60분 · 72장"),
}

SLIDES = {
    "s02": dict(
        kicker="ACTUAL CAUSE · 사실적 인과관계",
        title="Actual Cause — <em>But-For Test</em>, 그리고 원인이 여럿일 때",
        lead="피고의 행위가 없었다면 손해가 발생하지 않았을까요?",
        body=flow([
            ("① But-For Test", "피고 행위가 없었다면 손해가 생겼을까?", "blue"),
            ("② 그렇다면", "사실적 인과관계 <b>없음</b>", "amber"),
            ("③ 원인이 여럿", "Substantial Factor — 실질적 기여", "green"),
        ]) +
        mt(callout("tip", "예시", "의사의 과실 치료 — 어차피 같은 결과였을 것이라면 인과관계가 없습니다. 두 사람이 각각 행동했는데 어느 쪽도 단독 원인이 아니면 Substantial Factor로 넘어갑니다.", "padding:11px 15px;"), 12) +
        mt(callout("gate", "MBE 함정", "먼저 But-For, 원인이 여럿이면 <b>Substantial Factor</b> — 적용 순서를 기억하세요.", "padding:11px 15px;"), 10),
    ),
    "s03": dict(
        kicker="ALTERNATIVE LIABILITY · Summers v. Tice",
        title="원인을 특정할 수 없을 때 — <em>Alternative Liability</em>",
        lead="두 사냥꾼이 각각 총을 쐈고, 한 발이 원고의 눈에 맞았습니다. 누가 쐈는지는 알 수 없었습니다.",
        body=steps([
            ("① 사실", "두 사냥꾼이 각각 총을 쐈고, 한 발이 원고의 눈에 맞았습니다", "blue"),
            ("② 문제", "누가 쐈는지 <b>특정할 수 없습니다</b>", "amber"),
            ("③ 법리", "모두 과실이 있고 원인을 특정할 수 없으면 → <b>입증책임이 피고들에게</b> 넘어갑니다", "blue"),
            ("④ 결과", "두 사람 모두 책임 — Summers v. Tice (1948)", "green"),
        ], cols=2) +
        mt(callout("tip", "확장 — Market Share Liability", "Sindell v. Abbott (1980): 시장 점유율에 따라 책임을 나누는 법리도 인정됩니다. 다만 예외적인 법리입니다.", "padding:11px 15px;"), 12),
    ),
    "s04": dict(
        kicker="PROXIMATE CAUSE · 법적 인과관계",
        title="Proximate Cause — <em>위험의 범위</em>와 예견 가능성",
        lead="질문은 두 개입니다. 이 손해가 그 위험의 범위 안에 있는가, 그리고 예견 가능한가.",
        body=strip("질문", "이 손해가 <b>그 위험의 범위</b> 안에 있는가? · 그 결과가 <b>예견 가능</b>한가?") +
        mt(compare(
            "예견 가능 — 책임 있음",
            ["과속한 차가 보행자를 친 것", "결과의 발생 <b>방식</b>이 달라도 손해의 <b>종류</b>가 예견되면 책임"],
            "예견할 수 없는 종류 — 책임 없음",
            ["손해의 종류 자체가 전혀 예상 밖", "교통사고에서 통상 생기지 않는 종류의 손해"],
            lsub="가능", rsub="불가능"), 13) +
        mt(callout("gate", "MBE 함정", "기준은 '결과가 정확히 이렇게 될 것인가'가 아니라 <b>'손해의 종류가 위험의 범위 안인가'</b>입니다.", "padding:11px 15px;"), 12),
    ),
    "s05": dict(
        kicker="EGGSHELL SKULL · INTERVENING CAUSE",
        title="Eggshell Skull Rule과 <em>개입 원인</em>",
        lead="원고를 있는 그대로 받아들이고, 개입 원인은 <b>예견 가능성</b>으로 가릅니다.",
        body=grid([
            box("Eggshell Skull Rule", ["특별히 약한 체질이었다는 이유로 배상액을 깎을 수 없음", "가해자는 원고를 <b>있는 그대로</b> 받아들임", "고의 불법행위에도 그대로 적용"], "blue"),
            box("Intervening Cause — 기준은 예견 가능성", ["예견되는 개입: 구조 시도 · 의료 사고 · 후속 사고 → 책임 유지", "예견할 수 없는 개입: 제3자의 범죄 · 천재지변 → <b>Superseding Cause</b>, 책임 단절", "피고가 그 위험을 만들었다면 책임은 이어집니다"], "green"),
        ], 2) +
        mt(callout("gate", "MBE 함정", "피고의 과실에 뒤따른 종속적 개입이면 책임이 이어지고, 독립적·예측 불가한 개입이면 <b>대체 원인</b>이 됩니다.", "padding:11px 15px;"), 12),
    ),
    "s06": dict(
        kicker="DAMAGES · 손해배상",
        title="Damages — <em>Special · General</em>, 그리고 Collateral Source Rule",
        lead="과실에서는 손해가 반드시 증명되어야 합니다 — 명목적 배상은 없습니다.",
        body=cards([
            dict(n=1, t="Special Damages", c="blue", d="의료비 · 일실수입 — 계산되는 경제적 손해"),
            dict(n=2, t="General Damages", c="blue", d="통증 · 정신적 고통 — 비경제적 손해"),
            dict(n=3, t="Punitive Damages", c="amber", d="<b>무모한 행위</b>에만 — 단순 과실에는 허용되지 않음"),
            dict(n=4, t="Mitigation", c="green", d="손해 경감 의무 — 게을리한 부분은 배상받지 못함"),
        ], cols=4, minh=160) +
        mt(callout("gate", "Collateral Source Rule", "원고가 보험으로 보상을 받았더라도 배상액에서 <b>공제하지 않습니다</b>. 가해자는 보험의 존재로 책임을 줄일 수 없습니다.", "padding:11px 15px;"), 13) +
        mt(strip("한 줄", "과실에서는 손해가 없으면 소가 없고, 손해를 줄이지 않은 부분도 배상 받지 못합니다."), 11),
    ),
    "s07": dict(
        kicker="NIED · 과실에 의한 정신적 고통",
        title="NIED — <em>Zone of Danger</em> vs <em>Bystander</em>",
        lead="과실로 정신적 고통을 입은 경우 — 두 기준 중 어느 쪽인지가 먼저입니다.",
        body=compare(
            "Zone of Danger — 위험 지대",
            ["원고가 사고로 다칠 <b>위험에 노출</b>된 사람이어야 함", "가까이서 목격했지만 위험 지대 밖이면 성립하지 않음", "다수의 주는 신체 증상 요건을 둠"],
            "Bystander — 목격자",
            ["가족처럼 <b>밀접한 관계</b>", "사고 현장에서 <b>가까이 지켜보았고</b>", "충격으로 심각한 정신적 고통"],
            lsub="ZONE", rsub="BYSTANDER") +
        mt(callout("gate", "MBE 함정", "뉴스를 보거나 나중에 알게 된 경우는 해당되지 않습니다 — <b>현장에서 동시에</b> 목격했는지가 핵심입니다.", "padding:11px 15px;"), 13),
    ),
    "s08": dict(
        kicker="DEFENSES I · Contributory Negligence",
        title="Contributory Negligence와 <em>Last Clear Chance</em>",
        lead="전통적 규칙은 완전 항변 — 원고의 과실이 조금이라도 있으면 전액 불가입니다.",
        body=compare(
            "Contributory Negligence — 완전 항변",
            ["원고의 과실이 <b>조금이라도</b> 있으면 배상 전액 불가", "원고 측 과실이 드러나면 책임이 꺾임"],
            "Last Clear Chance — 완화",
            ["피고에게 사고를 피할 <b>마지막 기회</b>가 있었다면 기여 과실은 항변 불가", "피고가 실제로 피할 수 있었을 때만 적용"],
            lsub="BAR", rsub="EXCEPTION") +
        mt(callout("gate", "MBE 함정", "Last Clear Chance는 <b>기여 과실 체계에서만</b> 의미가 있습니다 — 비교과실 주에서는 역할이 달라집니다.", "padding:11px 15px;"), 13),
    ),
    "s09": dict(
        kicker="DEFENSES II · Comparative &amp; Assumption of Risk",
        title="Comparative Negligence와 <em>Assumption of Risk</em>",
        lead="현대의 다수 주는 비교과실을 씁니다. 먼저 <b>어느 제도가 적용되는 주</b>인지 확인하세요.",
        body=table(
            ["제도", "내용", "함정"],
            [
                ["<b>Pure Comparative</b>", "원고가 90% 잘못이어도 남은 10%를 받습니다", "원고 과실이 커도 전액 불가는 아님"],
                ["<b>Modified Comparative</b>", "원고의 과실이 50% <b>이하</b>일 때만 배상", "50% 포함 여부는 주마다 다름 — 조건을 읽을 것"],
                ["<b>Assumption of Risk</b>", "위험을 <b>실제로 알고</b> + <b>자발적으로</b> 감수", "Express / Implied — 합리적이지 않은 감수는 비교과실로 흡수"],
            ], widths=["22%", "42%", "36%"], fs=13.8) +
        mt(callout("tip", "순서", "1) 어느 주의 제도인가 → 2) 원고의 과실이 있는가 → 3) 위험을 알고 감수했는가.", "padding:11px 15px;"), 12),
    ),
    "s10": dict(
        kicker="MBE TRAPS · 제4강 핵심 함정",
        title="여섯 가지 함정 — <em>인과관계 · 배상 · 항변</em>",
        lead="문제를 읽을 때 어느 함정인지 먼저 생각해 보세요.",
        body=table(
            ["MBE 함정", "내용"],
            [
                ["<b>But-For가 통하지 않을 때</b>", "Substantial Factor Test를 사용"],
                ["<b>Alternative Liability</b>", "피고들이 모두 과실 + 원인을 특정할 수 없을 때"],
                ["<b>Proximate Cause</b>", "손해의 <b>종류</b>가 예견 가능한지를 본다"],
                ["<b>Collateral Source Rule</b>", "보험금은 배상액에서 공제하지 않는다"],
                ["<b>Last Clear Chance</b>", "기여 과실 체계에서만 의미가 있다"],
                ["<b>Assumption of Risk</b>", "위험을 실제로 알고 자발적으로 감수했는지"],
            ], widths=["28%", "72%"], fs=13.8) +
        mt(callout("gate", "한 줄", "인과관계는 <b>사실 → 법률</b> 순으로, 배상은 <b>손해의 종류</b>로, 항변은 <b>어느 주의 제도인지</b>로 봅니다.", "padding:11px 15px;"), 13),
    ),
    "s11": dict(
        kicker="MINI QUIZ · 종합 사례",
        title="사례 세 가지 — <em>인과관계 · 대안책임 · 비교과실</em>",
        lead="각 사례에서 먼저 적용할 법리를 골라 보세요.",
        body=cards([
            dict(n=1, t="Q1. 제한속도와 뛰어든 B", c="blue", d="A가 제한속도를 넘어 운전했고 그 시간에 B가 갑자기 도로에 뛰어들었습니다. A가 속도를 지켰더라도 B를 피할 수 없었을 수 있습니다.", foot="정답: But-For 부정 — 인과관계 없음"),
            dict(n=2, t="Q2. 누가 총을 쐈는가", c="amber", d="A와 B가 모두 부주의하게 총을 쐈고 누가 원인인지 특정할 수 없습니다.", foot="정답: Summers v. Tice — 두 사람 모두 책임"),
            dict(n=3, t="Q3. 손해 1억 · 과실 30%", c="green", d="원고의 손해는 1억, 원고의 과실은 30%. 그 주는 Modified Comparative이고 50% 이하면 배상받습니다.", foot="정답: 원고는 7천만 원을 받음"),
        ], 3, minh=200),
    ),
    "s12": dict(
        kicker="SUMMARY · 제4강 정리 & 다음 강",
        title="제4강 정리 — <em>인과 · 배상 · 항변</em> 세 축",
        lead="다음 강은 엄격책임과 제조물 책임입니다.",
        body=cards([
            dict(n=1, t="인과관계", c="blue", d="But-For → Substantial Factor · Alternative Liability(Summers)"),
            dict(n=2, t="배상", c="blue", d="Special·General · 징벌은 무모한 행위만 · Collateral Source Rule · Mitigation"),
            dict(n=3, t="NIED", c="blue", d="Zone of Danger 또는 Bystander — 현장에서 동시 목격"),
            dict(n=4, t="항변", c="green", d="Contributory · Last Clear Chance · Comparative(Pure/Modified) · Assumption of Risk"),
        ], cols=4, minh=178) +
        mt(callout("tip", "다음 제5강", "<b>Strict Liability & Products Liability.</b> 야생동물·가축, 위험한 활동 6요소, 제조물 책임 3대 청구원인, 상업적 공급자 요건, 결함의 세 유형, 그리고 항변을 다룹니다.", "padding:11px 16px;"), 14) +
        mt(strip("오늘의 한 줄", "책임은 인과가 <b>끊기지 않는 곳</b>까지, 배상은 <b>예견되는 손해</b>까지입니다."), 11),
    ),
}
