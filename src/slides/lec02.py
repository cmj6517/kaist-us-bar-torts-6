# -*- coding: utf-8 -*-
"""제2강 — 고의 불법행위 II (재산) & 항변사유 (Defenses)"""
from slide_kit import *

COVER = {
    "h1": "고의 불법행위 II<br>&amp; <em>항변사유</em>",
    "sub": "미국 변호사시험(MBE) Torts · 제2강<br>재산에 대한 침해 — Trespass · Conversion, 그리고 다섯 가지 항변",
    "visual": cover_visual("재산 침해와 항변", [
        ("01", "Trespass to Land", "물리적 침입 — 손해 불요"),
        ("02", "Chattels vs Conversion", "침해의 정도가 기준 · 배상액 차이"),
        ("03", "Consent", "명시·묵시·범위 초과"),
        ("04", "항변 4종", "Self-Defense · Property · Necessity · Shopkeeper"),
    ], sub="6강 · 약 60분 · 72장"),
}

SLIDES = {
    "s02": dict(
        kicker="TRESPASS TO LAND · 토지 침입",
        title="Trespass to Land — <em>물리적 침입</em>, 손해는 필요 없다",
        lead="의도한 것은 <b>침입</b>이면 충분합니다. 땅 주인을 몰랐어도, 손해를 몰랐어도 성립합니다.",
        body=flow([
            ("① 물리적 침입", "사람 · 돌 · 나무 · 상공 · 지하", "blue"),
            ("② 침입의 의도", "땅 주인 · 손해를 몰라도", "blue"),
            ("→ 성립", "손해 없어도 Trespass", "green"),
        ]) +
        mt(grid([
            box("침입으로 보는 것", ["지표 · 상공 · 지하", "비행기가 <b>합리적 범위를 넘어</b> 지나가는 것은 아님", "나가 달라는 요구를 듣고도 남는 것"], "blue"),
            box("항변이 되지 않는 것", ["<b>실수</b> — 길을 잘못 들어간 땅도 침입", "손해 없음 — 소액의 명목적 배상", "땅 주인을 몰랐던 것"], "red"),
        ], 2), 13) +
        mt(callout("tip", "왜 손해 없이도 될까", "Trespass to Land는 인명이 아니라 <b>토지의 배타적 지배</b>를 보호합니다. 그래서 손해가 없어도 소가 됩니다.", "padding:11px 15px;"), 12),
    ),
    "s03": dict(
        kicker="CHATTELS vs CONVERSION · 동산 침해",
        title="Trespass to Chattels vs Conversion — <em>침해의 정도</em>와 배상액",
        lead="가벼운 간섭이면 Trespass to Chattels, 사용을 <b>사실상 빼앗으면</b> Conversion입니다.",
        body=table(
            ["구분", "Trespass to Chattels", "Conversion"],
            [
                ["간섭의 정도", "가벼운 간섭 — 잠깐 옮김 · 빌림", "중대한 간섭 — 물건을 가져가거나 망가뜨려 <b>사용 불가</b>"],
                ["배상액", "실제 손해 — 임대료 · 수리비", "그 때와 장소의 <b>시장가격, 물건 전체의 가치</b>"],
                ["고의", "고의 필요 — 소유자를 몰라도 항변 불가", "같음 — <b>선의 매수자</b>도 진짜 주인에게 반환"],
                ["구제", "손해배상", "물건 반환 또는 가치 배상 — 원고가 선택"],
            ], widths=["16%", "36%", "48%"], fs=13.8) +
        mt(callout("gate", "MBE 함정", "Conversion인지 가르는 질문은 <b>'얼마나 심하게 간섭했는가'</b>입니다. 배상액은 <b>물건 전체 가치</b> — 손해가 크게 뛰는 지점입니다.", "padding:11px 15px;"), 13),
    ),
    "s04": dict(
        kicker="CONSENT · 동의",
        title="Consent — 동의가 있으면 <em>고의 불법행위</em>가 성립하지 않는다",
        lead="명시적이든 묵시적이든 좋습니다. 그러나 <b>범위</b>가 핵심입니다.",
        body=cards([
            dict(n=1, t="명시적 동의", c="blue", d="말이나 계약으로 범위를 정해 동의합니다.", foot="Express"),
            dict(n=2, t="묵시적 동의", c="blue", d="상황·관행으로 추정 — 가벼운 스포츠 경기의 통상적 접촉 등", foot="Implied"),
            dict(n=3, t="범위 초과", c="red", d="동의한 범위를 넘으면 <b>동의가 없었던 것</b>과 같습니다", foot="함정"),
            dict(n=4, t="무효인 동의", c="amber", d="속임수로 얻은 동의 · 동의 능력 없는 사람 · 위법한 행위에 대한 동의", foot="Invalid"),
        ], cols=4, minh=172) +
        mt(callout("tip", "예시로 확인", "주사를 맞는 데 동의했는데 수술까지 했다면 <b>범위 초과</b> — 그 부분은 고의 불법행위입니다.", "padding:11px 15px;"), 13),
    ),
    "s05": dict(
        kicker="SELF-DEFENSE · 정당방위",
        title="Self-Defense & Defense of Others — <em>비례 원칙</em>과 치명적 무력",
        lead="합리적으로 믿었어야 하고, 필요한 정도의 무력만 써야 합니다.",
        body=row([
            box("Self-Defense 요건", ["폭행을 당하거나 곧 당한다는 <b>합리적 믿음</b>", "방어에 <b>필요한 정도</b>의 무력만 — 비례 원칙", "치명적 무력은 상대도 <b>치명적 무력</b>을 쓸 것 같을 때만", "먼저 폭력을 시작한 사람은 원칙적으로 불가"], "blue"),
            box("Defense of Others", ["타인을 돕는 경우", "다수설: 실제 공격 여부가 아니라 <b>합리적으로 그렇게 믿었는지</b>", "현대의 기준은 합리성 — 전통적 'alter ego' 규칙은 소수"], "green"),
        ], 2) +
        mt(callout("gate", "MBE 함정", "주먹으로 때린다고 <b>총을 쏠 수는 없습니다</b>. 먼저 공격한 사람도 물러난 뒤 재공격하면 방어가 가능해집니다.", "padding:11px 15px;"), 12),
    ),
    "s06": dict(
        kicker="DEFENSE OF PROPERTY · 재산 방어",
        title="Defense of Property — <em>치명적 무력 금지</em>와 Katko v. Briney",
        lead="사람의 생명이 재산보다 중요합니다.",
        body=cards([
            dict(n=1, t="요청 먼저", c="blue", d="나가 달라고 요청하고, 그래도 계속되면 합리적 무력", foot="Reasonable force"),
            dict(n=2, t="치명적 무력 금지", c="red", d="재산 보호를 위해 사람에게 치명적 위해를 가할 수 없음", foot="No deadly force"),
            dict(n=3, t="Katko v. Briney (1971)", c="blue", d="빈집에 산탄총 함정 설치 → 침입자가 다침 → <b>함정 설치자 책임</b>", foot="대표 판례"),
            dict(n=4, t="생명이 위험하면", c="amber", d="자신의 생명이 위험한 경우에는 정당방위가 우선", foot="예외"),
        ], cols=4, minh=176) +
        mt(callout("gate", "MBE 함정", "재산을 지키려는 <b>기계적 장치(spring gun)</b>는 사람이 없는 동안 설치했더라도 책임을 피하기 어렵습니다.", "padding:11px 15px;"), 12),
    ),
    "s07": dict(
        kicker="NECESSITY · 긴급피난",
        title="Necessity — <em>Public(절대 항변)</em> vs <em>Private(손해 배상)</em>",
        lead="필요는 자연재해나 긴급한 위험을 피하기 위해 타인의 재산에 침입하는 항변입니다.",
        body=compare(
            "Public Necessity — 절대적 항변",
            ["불특정 다수 · 공공의 이익을 위한 경우", "손해배상 책임 <b>없음</b>", "예: 화재 확산을 막기 위해 건물 허물기"],
            "Private Necessity — 사적 필요",
            ["자기 자신·재산을 지키기 위한 경우", "침입은 위법하지 않지만 <b>실제 손해는 배상</b>", "Vincent v. Lake Erie (1910): 폭풍우를 피해 배를 부두에 묶음 → 부두 손해 배상"],
            lsub="PUBLIC", rsub="PRIVATE") +
        mt(callout("gate", "MBE 함정", "사적 필요는 <b>책임을 없애 주지 않습니다</b> — 불법행위 책임은 면제되지만 <b>손해배상</b>은 남습니다.", "padding:11px 15px;"), 13),
    ),
    "s08": dict(
        kicker="SHOPKEEPER'S PRIVILEGE · 상점 주인의 권한",
        title="Shopkeeper's Privilege — <em>합리적 의심 · 시간 · 방식</em>",
        lead="의심만으로 붙잡으면 False Imprisonment. 요건을 갖춘 구금만 허용됩니다.",
        body=steps([
            ("① 합리적인 의심", "그 사람이 훔쳤다고 믿을 만한 이유 — 단순한 추측은 불가", "blue"),
            ("② 합리적인 시간과 방식", "조사는 합리적인 시간 동안 합리적인 방식으로", "blue"),
            ("③ 정중한 구금", "합리적인 범위 안에서 구금", "blue"),
            ("④ 경찰 인계까지", "조사가 끝나거나 경찰에 인계할 때까지만", "green"),
        ], cols=2) +
        mt(callout("gate", "MBE 함정", "방식이 과도하거나 시간이 너무 길면 권한이 사라지고 <b>False Imprisonment</b>가 성립합니다.", "padding:11px 15px;"), 12),
    ),
    "s09": dict(
        kicker="DISCIPLINE · ARREST · 징계와 체포",
        title="Discipline &amp; Arrest — <em>합리성</em>이 기준입니다",
        lead="부모·교사의 징계, 그리고 경찰관과 일반 시민의 체포 권한을 구별합니다.",
        body=table(
            ["구분", "징계 Discipline", "체포 Arrest"],
            [
                ["<b>부모 · 교사</b>", "합리적인 범위의 징계 가능 — 과도한 체벌은 항변 불가", "—"],
                ["<b>경찰관</b>", "—", "중죄: <b>합리적 믿음</b> · 경범죄: 실제 범행"],
                ["<b>일반 시민</b>", "—", "중죄: 실제로 범인임을 확인 · 경범죄: <b>현장에서만</b>"],
            ], widths=["16%", "40%", "44%"], fs=14) +
        mt(callout("tip", "차이를 기억하세요", "경찰관은 <b>합리적 믿음</b>이면 충분하고, 일반 시민은 <b>실제 범행</b>이 요구됩니다.", "padding:11px 15px;"), 13) +
        mt(strip("과도한 무력", "체포 과정에서 과도한 무력을 쓰면 별도의 책임이 생깁니다 — 상점 주인의 권한과 함께 기억해 두세요."), 11),
    ),
    "s10": dict(
        kicker="MBE TRAPS · 항변사유 비교",
        title="MBE 함정 — <em>합리적 믿음</em>이 통하는 곳, <em>실수</em>가 통하지 않는 곳",
        lead="선택지를 가르는 것은 '합리적 믿음'과 '범위'입니다.",
        body=table(
            ["항변", "핵심 기준", "MBE 함정"],
            [
                ["<b>Self-Defense</b>", "합리적 믿음 + 비례 원칙", "치명적 무력은 치명적 위협에만 · 먼저 공격한 자는 원칙 불가"],
                ["<b>Defense of Property</b>", "합리적 무력, 요청 먼저", "<b>치명적 무력 · 함정 절대 불가</b> (Katko)"],
                ["<b>Consent</b>", "동의의 <b>범위</b>가 핵심", "범위 초과 → 고의 불법행위 · 속임수 동의 무효"],
                ["<b>Necessity</b>", "공적=절대 항변 / 사적=손해 배상", "사적 필요는 책임을 없애 주지 않음 (Vincent)"],
                ["<b>실수 (Mistake)</b>", "—", "Trespass · Conversion에서 <b>항변 불가</b>"],
            ], widths=["19%", "34%", "47%"], fs=13.5) +
        mt(callout("gate", "한 줄 정리", "<b>합리적 믿음</b>이면 충분한 것은 Self-Defense · Defense of Others뿐이고, 재산과 토지 침입에서는 <b>실수가 항변이 되지 않습니다</b>.", "padding:11px 15px;"), 13),
    ),
    "s11": dict(
        kicker="MINI QUIZ · 사례 적용",
        title="사례 세 가지 — <em>요건을 하나라도 벗어나면</em> 항변은 무너진다",
        lead="각 사례에서 어느 항변인지, 그 요건을 채웠는지 확인해 보세요.",
        body=cards([
            dict(n=1, t="Q1. 경계를 넘은 울타리", c="blue", d="A가 자기 땅이라고 생각하고 이웃 땅에 울타리를 세웠습니다. 사실은 경계를 넘은 것이었습니다. Trespass to Land일까요?", foot="정답: 예 — 실수는 항변 불가"),
            dict(n=2, t="Q2. 폭풍우와 선착장", c="amber", d="A가 폭풍을 피하려고 B의 선착장에 보트를 대었고, 선착장 일부가 부서졌습니다. A는 책임을 질까요?", foot="정답: 사적 필요 — 실제 손해는 배상"),
            dict(n=3, t="Q3. 30분 넘은 조사", c="red", d="가게 주인이 30분 넘게 창고에 손님을 가둔 채 조사를 했습니다. Shopkeeper's Privilege가 인정될까요?", foot="정답: 아님 — 시간·방식이 비합리적"),
        ], 3, minh=200),
    ),
    "s12": dict(
        kicker="SUMMARY · 제2강 정리 & 다음 강",
        title="제2강 정리 — 재산 침해 <em>3가지</em>, 항변 <em>5가지</em>",
        lead="이 중 세 가지 — 비례, 치명적 무력, 공적·사적 필요 — 를 특히 기억하세요.",
        body=cards([
            dict(n=1, t="Trespass to Land", c="blue", d="물리적 침입 + 의도 — <b>손해·실수 무관</b>"),
            dict(n=2, t="Chattels · Conversion", c="blue", d="침해의 정도가 기준 — Conversion은 <b>전체 가치</b> 배상"),
            dict(n=3, t="Consent", c="blue", d="명시·묵시 — <b>범위 초과</b>면 고의 불법행위"),
            dict(n=4, t="나머지 항변", c="green", d="Self-Defense(비례) · Property(치명 금지) · Necessity(공적/사적) · Shopkeeper"),
        ], cols=4, minh=170) +
        mt(callout("tip", "다음 제3강", "<b>Negligence I — Duty와 Breach.</b> 합리적인 사람 기준, 아동·전문가, Palsgraf, 부작위 의무, 토지 점유자의 의무, Learned Hand Formula, Negligence Per Se, Res Ipsa Loquitur를 다룹니다.", "padding:11px 16px;"), 14) +
        mt(strip("오늘의 한 줄", "항변은 <b>요건을 하나라도 벗어나면 무너집니다</b> — 그리고 실수는 항변이 아닙니다."), 11),
    ),
}
