# -*- coding: utf-8 -*-
"""제5강 — 엄격책임 & 제조물책임 (Strict Liability & Products Liability)"""
from slide_kit import *

COVER = {
    "h1": "엄격책임 &amp;<br><em>제조물책임</em>",
    "sub": "미국 변호사시험(MBE) Torts · 제5강<br>Wild · Domestic Animals · Abnormally Dangerous Activity · Products Liability · Defect 3유형 · Defenses",
    "visual": cover_visual("과실 없이도 책임", [
        ("01", "동물", "Wild=엄격 · Domestic=One-Bite"),
        ("02", "위험한 활동", "Restatement 6요소"),
        ("03", "제조물 3원인", "Strict · Negligence · Warranty"),
        ("04", "결함 3유형", "제조상 · 설계상 · 경고"),
    ], sub="6강 · 약 60분 · 72장"),
}

SLIDES = {
    "s02": dict(
        kicker="STRICT LIABILITY · 동물",
        title="Wild vs Domestic Animals — <em>엄격책임</em>과 <em>One-Bite Rule</em>",
        lead="엄격책임은 과실이 아니라 <b>위험의 분배</b>에서 나옵니다.",
        body=compare(
            "Wild Animals — 엄격책임",
            ["길들이지 않은 동물 · 위험한 습성을 가진 동물", "과실이 없어도 책임 — 그 동물의 <b>위험한 습성</b>에서 나온 손해", "남의 땅에 들어간 경우에도 책임"],
            "Domestic Animals — 원칙은 과실",
            ["소 · 말 · 개처럼 보통 기르는 동물", "원칙적으로 <b>과실</b>을 증명해야 책임", "주인이 <b>위험한 습성을 알았거나 알았어야</b> 하면 → 엄격책임 (One-Bite Rule)"],
            lsub="STRICT", rsub="NEGLIGENCE") +
        mt(callout("gate", "MBE 함정", "야생동물은 <b>과실 없이도</b> 책임 — 다만 그 손해가 그 동물을 위험하게 만드는 <b>습성</b>에서 나온 것이어야 합니다.", "padding:11px 15px;"), 13),
    ),
    "s03": dict(
        kicker="ABNORMALLY DANGEROUS ACTIVITY · 6요소",
        title="위험한 활동 — Restatement의 <em>여섯 가지 요소</em>",
        lead="여섯 요소를 종합해 판단합니다. 대표는 <b>발파</b>와 <b>유독물질</b>입니다.",
        body=steps([
            ("① 높은 정도의 위해 위험", "위험의 정도가 높은가", "blue"),
            ("② 위험의 중대성", "일어나면 손해가 중대한가", "blue"),
            ("③ 주의로 제거할 수 없음", "합리적 주의로 없앨 수 없는 성질인가", "blue"),
            ("④ 통상적 사용이 아님", "일상적인 사용이 아닌가", "blue"),
            ("⑤ 부적절한 장소", "그 장소에서 하기에 부적절한가", "blue"),
            ("⑥ 사회적 가치와의 비교", "사회적 가치가 위험을 정당화하는가", "green"),
        ], cols=3) +
        mt(grid([
            callout("warn", "Indiana Harbor Belt", "유독물질의 <b>운반</b>은 주의로 위험을 통제할 수 있다는 이유로 엄격책임을 부정한 판결도 있습니다.", "padding:11px 15px;"),
            callout("gate", "손해의 범위", "그 활동이 만든 <b>위험의 범위 안</b>의 손해여야 책임이 있습니다 — Foster v. Preston Mill.", "padding:11px 15px;"),
        ], 2), 12),
    ),
    "s04": dict(
        kicker="PRODUCTS LIABILITY · 3대 청구원인",
        title="제조물 책임 — <em>Strict · Negligence · Warranty</em>",
        lead="세 가지는 배타적이지 않습니다 — 함께 주장할 수 있습니다.",
        body=cards([
            dict(n=1, t="Strict Liability", c="blue", d="결함이 있고 그 결함 때문에 다쳤다면 <b>과실 증명 없이</b> 책임", foot="엄격책임"),
            dict(n=2, t="Negligence", c="blue", d="제조업자가 합리적인 주의를 다하지 않았다는 것을 증명", foot="과실"),
            dict(n=3, t="Breach of Warranty", c="amber", d="UCC 묵시적 담보 위반 — 상품성 · 특정 목적 적합성. <b>상인 요건 · Privity · 고지 의무</b>가 붙습니다", foot="담보책임"),
        ], cols=3, minh=176) +
        mt(callout("gate", "MBE 함정", "MBE는 보통 <b>엄격책임</b>을 기본으로 놓고 과실·담보 위반과 비교합니다. 담보 위반은 <b>Privity</b>와 고지 의무를 잊지 마세요.", "padding:11px 15px;"), 13),
    ),
    "s05": dict(
        kicker="STRICT LIABILITY · 5요건",
        title="엄격책임의 요건 — <em>Commercial Supplier</em>가 필수",
        lead="이 요건 중 하나라도 빠지면 엄격책임은 무너집니다.",
        body=cards([
            dict(n=1, t="Commercial Supplier", c="red", d="제조 · 도매 · 소매업자 — <b>상업적으로 판매</b>하는 사람. 개인 간 중고 거래는 해당 없음"),
            dict(n=2, t="결함", c="blue", d="제조상 · 설계상 · 경고의 결함이 있어야 합니다"),
            dict(n=3, t="판매 시점의 존재", c="blue", d="그 결함이 <b>판매된 때에 이미</b> 존재했어야 합니다"),
            dict(n=4, t="인과관계", c="blue", d="결함이 원고의 손해를 일으켰어야 합니다"),
            dict(n=5, t="예견 가능한 사용", c="green", d="예견 가능한 방식으로 사용되면 충분합니다"),
        ], cols=5, minh=190) +
        mt(callout("gate", "함정 두 가지", "원고는 제조업자의 <b>과실</b>을 증명할 필요가 없지만 <b>결함</b>은 증명해야 합니다. 그리고 <b>Privity는 필요하지 않습니다</b>.", "padding:11px 15px;"), 13),
    ),
    "s06": dict(
        kicker="DEFECT ① · Manufacturing Defect",
        title="제조상 결함 — <em>설계에서 벗어난</em> 제품",
        lead="설계는 문제없어도, 그 특정 물건이 정상적으로 만들어지지 않았을 때입니다.",
        body=grid([
            box("무엇인가", ["의도한 설계에서 <b>벗어난</b> 것", "다른 물건이 들어갔거나 · 조립이 잘못되거나 · 재료가 기준에 맞지 않음", "그 특정 물건만의 문제"], "blue"),
            box("어떻게 증명하나", ["원고는 제조업체의 <b>과실</b>을 증명할 필요 없음", "결함을 <b>간접적으로</b> 증명하는 방식이 사용됨", "제조업자가 품질 검사를 철저히 했더라도 결함이 판매 시점에 있으면 책임"], "green"),
        ], 2) +
        mt(callout("tip", "Escola v. Coca Cola (1944)", "탄산음료 병이 터졌고, 법원은 사고 자체로 과실을 추정했습니다 — Traynor 판사의 병행 의견이 제조물 엄격책임의 출발점입니다.", "padding:11px 15px;"), 13),
    ),
    "s07": dict(
        kicker="DEFECT ② · Design Defect",
        title="설계상 결함 — <em>Consumer Expectation</em> vs <em>Risk-Utility</em>",
        lead="모든 제품이 설계대로 만들어졌는데도, <b>설계 자체</b>가 불합리하게 위험한 경우입니다.",
        body=compare(
            "Consumer Expectation — 소비자 기대 기준",
            ["일반 소비자가 예상할 수 있는 <b>안전성</b>보다 위험하면 결함", "이해하기 쉬운 기준 — 단순한 제품에 적합"],
            "Risk-Utility — 위험과 유용성의 형량",
            ["설계로 인한 <b>위험의 크기</b>를 제품의 <b>유용성</b>과, 더 안전하게 설계할 수 있었는지와 비교", "복잡한 제품(자동차·기계)에서 널리 사용 — Barker v. Lull"],
            lsub="CONSUMER", rsub="RISK-UTILITY") +
        mt(callout("gate", "MBE 함정", "누구나 아는 <b>명백한 위험</b>(칼날·뜨거운 커피)은 보통 결함이 아닙니다 — 다만 항상 그런 것은 아닙니다.", "padding:11px 15px;"), 13),
    ),
    "s08": dict(
        kicker="DEFECT ③ · Failure to Warn",
        title="경고의 결함 — <em>알려지지 않은 위험</em>을 알리지 않았다",
        lead="예측 불가능하거나 알려지지 않은 위험이 대상입니다. 누구나 아는 위험은 경고할 필요가 없습니다.",
        body=cards([
            dict(n=1, t="무엇을 경고하나", c="blue", d="예측 불가능 · 알려지지 않은 위험. 경고는 <b>이해하기 쉽고 눈에 띄어야</b> 합니다"),
            dict(n=2, t="Learned Intermediary", c="amber", d="전문의약품: 제조업자는 <b>의사</b>에게 경고하면 충분 — 환자에게 직접 알릴 의무는 없음"),
            dict(n=3, t="계속 갱신", c="green", d="합리적으로 알 수 있는 위험을 경고하고, 나중에 알게 된 위험은 경고를 갱신"),
        ], cols=3, minh=170) +
        mt(callout("gate", "MBE 함정", "경고의 결함에서는 <b>알려지지 않은 위험이었는지</b>와 <b>경고의 내용이 충분했는지</b>가 쟁점입니다.", "padding:11px 15px;"), 13),
    ),
    "s09": dict(
        kicker="DEFENSES · 제조물 책임의 항변",
        title="항변 — <em>Comparative · Misuse · Assumption of Risk · State of the Art</em>",
        lead="핵심은 오용이 <b>예측 가능했는지</b>입니다.",
        body=cards([
            dict(n=1, t="Comparative Fault", c="blue", d="원고의 과실은 배상액 감액 사유 — 다만 제조상 결함에서는 <b>제한적</b>"),
            dict(n=2, t="Assumption of Risk", c="blue", d="위험을 알면서도 자발적으로 사용했다면 항변"),
            dict(n=3, t="Misuse", c="amber", d="<b>예측 가능한 오용</b> → 제조업자 책임 / 전혀 예측할 수 없는 기이한 사용 → 항변"),
            dict(n=4, t="State of the Art", c="green", d="당시 기술로 더 안전하게 만들 수 없었다면 설계 결함 아님 — 주마다 차이"),
        ], cols=4, minh=176) +
        mt(callout("gate", "MBE 함정", "오용이 <b>예측 가능</b>했는지가 기준 — 소비자가 이상하게 썼더라도 예견할 수 있었다면 제조업자가 책임집니다.", "padding:11px 15px;"), 13),
    ),
    "s10": dict(
        kicker="MBE TRAPS · 제5강 핵심 함정",
        title="제조물 문제의 출발점 — <em>결함 유형</em> 가려내기",
        lead="문제에서 제품이 나오면 먼저 어떤 결함 유형인지 가립니다.",
        body=table(
            ["MBE 함정", "내용"],
            [
                ["<b>상업적 판매자</b>", "Strict Liability의 전제 — 개인의 중고 판매는 해당 없음"],
                ["<b>결함 유형 질문</b>", "설계대로 만들지 않았나(제조) · 설계 자체가 위험한가(설계) · 위험을 알리지 않았나(경고)"],
                ["<b>제조업자 아닌 유통업자</b>", "제조물 책임은 유통업자에게도 적용"],
                ["<b>증명 대상</b>", "과실은 증명 불요 — 그러나 <b>결함은 증명</b>해야 함"],
                ["<b>설계 결함</b>", "위험-유용성 기준이 자주 사용 — 명백한 위험은 보통 결함 아님"],
                ["<b>경고의 결함</b>", "알려지지 않은 위험이었는지가 핵심 — Learned Intermediary"],
            ], widths=["26%", "74%"], fs=13.5) +
        mt(callout("gate", "한 줄", "제품이 나오면 → <b>상업적 판매자인가 → 어떤 결함인가 → 과실인가 결함인가</b> 순으로 봅니다.", "padding:11px 15px;"), 13),
    ),
    "s11": dict(
        kicker="MINI QUIZ · 사례 세 가지",
        title="사례 — <em>상업적 판매자 · 결함 유형 · 경고</em>",
        lead="각 사례에서 어느 요건이 쟁점인지 먼저 찾아보세요.",
        body=cards([
            dict(n=1, t="Q1. 개인 간 중고 판매", c="blue", d="A가 중고 휴대전화를 개인에게 팔았는데, 그 전화기의 배터리에 결함이 있어 구매자가 다쳤습니다. A는 엄격책임을 질까요?", foot="정답: 아님 — 상업적 판매자가 아님 (과실은 별개)"),
            dict(n=2, t="Q2. 살균했는데 미생물", c="amber", d="제조업자가 병을 만들 때 살균 과정을 거쳤는데 한 병에서 미생물이 검출되어 소비자가 다쳤습니다. 설계는 문제가 없었다면?", foot="정답: 제조상 결함"),
            dict(n=3, t="Q3. 의사에게만 설명", c="green", d="의약품의 부작용을 의사에게 충분히 설명했고 환자에게 직접 알리지 않았습니다. 책임이 있을까요?", foot="정답: Learned Intermediary — 의사에게 경고한 것으로 충분할 수 있음"),
        ], 3, minh=200),
    ),
    "s12": dict(
        kicker="SUMMARY · 제5강 정리 & 다음 강",
        title="제5강 정리 — <em>엄격책임</em>은 위험의 분배에서 시작한다",
        lead="다음 강은 명예훼손·사생활·사용자 책임과 MBE 실전 전략입니다.",
        body=cards([
            dict(n=1, t="동물", c="blue", d="Wild = 엄격 / Domestic = 과실 + One-Bite Rule"),
            dict(n=2, t="위험한 활동", c="blue", d="6요소 + 위험의 범위 안의 손해"),
            dict(n=3, t="제조물 3원인", c="blue", d="Strict · Negligence · Warranty — 상업적 공급자 필수"),
            dict(n=4, t="결함 3유형", c="green", d="제조상 · 설계상 · 경고 — 유형을 가려내는 것이 출발점"),
        ], cols=4, minh=170) +
        mt(callout("tip", "다음 제6강", "<b>명예훼손·사생활·사용자책임 & MBE 실전 전략.</b> Defamation 요건과 Actual Malice, Privacy 4유형, Nuisance, Respondeat Superior, Joint & Several, 그리고 3초 오답 소거 루틴과 전 범위 치트시트를 다룹니다.", "padding:11px 16px;"), 14) +
        mt(strip("오늘의 한 줄", "엄격책임은 <b>상업적 공급자</b>와 <b>결함</b>에서 시작하고, 결함은 <b>세 유형</b>으로 가릅니다."), 11),
    ),
}
