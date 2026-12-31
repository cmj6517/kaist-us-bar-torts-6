# -*- coding: utf-8 -*-
"""제6강 — 명예훼손·사생활·사용자책임 & MBE 실전 전략"""
from scripts_data import S

LECTURE = {
    "no": 6,
    "tag": "제6강",
    "title": "명예훼손·사생활·사용자책임 & MBE 실전 전략",
    "subtitle": "Defamation Common Law 4요건(Libel vs Slander·Slander Per Se 4종) · Constitutional Limitations(NYT v. Sullivan Actual Malice·Gertz) · Privacy 4유형(Intrusion·Appropriation·False Light·Public Disclosure) · Nuisance(Private vs Public) · Vicarious Liability(Respondeat Superior·Frolic vs Detour·Independent Contractor) · Joint & Several(Contribution vs Indemnity) · MBE 3초 오답 소거 루틴 · 전 범위 치트시트",
    "slides": [
        S("s01", "표지 — 명예훼손·사생활·사용자책임 & MBE 실전 전략 제6강",
          "여러분, 마지막 여섯 번째 시간입니다. KAIST 창업원 최명재입니다. 오늘은 Torts의 마지막 영역인 Defamation과 Privacy, 그리고 책임의 확장 주제인 Vicarious Liability와 공동 책임을 다룹니다. 마무리로, MBE에서 오답을 빠르게 소거하는 루틴과 전 범위 치트시트를 정리합니다. 명예훼손은 요건보다 헌법적 제한이 훨씬 중요합니다. 사생활 침해는 네 가지 유형을 구별하는 것이 핵심입니다. 슬라이드 PDF와 치트시트도 강의 페이지에서 내려받을 수 있습니다. 제6강을 시작하겠습니다."),
        S("s02", "Defamation Common Law 4요건 — Libel vs Slander·Slander Per Se",
          "먼저 Defamation, 명예훼손입니다. Common Law의 요건은 네 가지입니다. 첫째, 명예를 훼손하는 사실의 진술이어야 합니다. 의견이나 과장은 해당하지 않습니다. 둘째, 원고를 지칭해야 합니다. 이름을 대지 않아도 주변에서 알 수 있으면 충분합니다. 셋째, Publication, 제3자에게 전달되어야 합니다. 넷째, 손해가 있어야 합니다. 여기서 Libel과 Slander를 나눕니다. Libel은 글이나 영상처럼 항구적인 형태이고 손해를 추정합니다. Slander는 말로 한 것이고 원칙적으로 특별 손해를 증명해야 합니다. 다만 Slander Per Se, 말로 한 경우에도 특별 손해 없이 인정되는 네 가지가 있습니다. 범죄를 저질렀다는 말, 옮을 병에 걸렸다는 말, 직업이나 사업에 관한 말, 그리고 부정한 관계에 관한 말입니다."),
        S("s03", "Constitutional Limitations — Actual Malice와 Gertz",
          "다음은 헌법적 제한입니다. 첫째, Public Official, 공직자입니다. New York Times v. Sullivan 사건에서 대법원은 공직자가 명예훼손으로 배상받으려면 Actual Malice, 실제 악의를 증명해야 한다고 했습니다. 실제 악의는 허위임을 알았거나 진실을 무모하게 무시한 것을 말합니다. 둘째, Public Figure, 공인도 마찬가지입니다. 셋째, Private Figure, 사인입니다. Gertz v. Robert Welch 사건에서 대법원은 사인에게는 과실만 있어도 실제 손해의 배상을 받을 수 있다고 했습니다. 다만 징벌적 배상과 추정 손해는 실제 악의를 요구합니다. 그리고 공적 관심사가 아닌 사적 문제라면 Dun & Bradstreet 판결처럼 실제 악의 없이도 징벌적 배상이 가능합니다."),
        S("s04", "Defamation의 항변 — Truth·Privilege",
          "명예훼손의 항변입니다. 첫째, Truth, 진실입니다. 진실은 완전한 항변입니다. 둘째, Consent, 동의입니다. 셋째, 절대적 특권입니다. 입법부의 발언, 사법 절차에서의 진술, 행정기관의 통신, 배우자 사이의 대화가 해당합니다. 넷째, 조건부 특권입니다. 공동의 이익을 위한 진술, 보도 기관의 공정한 보도가 대표적입니다. 조건부 특권은 악의가 있으면 깨집니다. 여기서 함정은, 의견과 사실의 구별입니다. 표현이 맥락상 사실로 읽힐 수 있다면 의견이라고 해서 면책되지 않습니다. 그래서 명예훼손 문제는 먼저 이 진술이 사실에 관한 것인지, 그다음 공인인지 사인인지의 순서로 접근하면 됩니다."),
        S("s05", "Privacy 4유형 — Intrusion·Appropriation·False Light·Public Disclosure",
          "다음은 Privacy, 사생활 침해입니다. 네 가지 유형이 있습니다. 첫째, Intrusion, 사생활에의 침입입니다. 사적인 공간이나 대화에 부당하게 침입하는 것으로, 공개는 필요하지 않습니다. Hamberger v. Eastman 사건에서 집주인이 침실에 도청 장치를 설치한 경우가 그 예입니다. 둘째, Appropriation, 성명이나 초상의 도용입니다. 상업적 이익을 위해 타인의 이름이나 초상을 허락 없이 쓰는 것입니다. Pavesich 사건이 최초의 사례이고, Midler v. Ford는 목소리를 인정했습니다. 셋째, False Light, 허위의 공표입니다. 넷째, Public Disclosure of Private Facts, 사적 사실의 공개입니다. 이 유형에서는 뉴스 가치, Newsworthiness가 항변이 됩니다. 공인에 대한 False Light에는 실제 악의가 요구됩니다."),
        S("s06", "Nuisance — Private vs Public Nuisance와 구제수단",
          "Nuisance, 방해는 토지의 사용과 향유를 방해하는 것입니다. Private Nuisance는 특정인의 토지 사용을 실질적이고 비합리적으로 방해하는 경우입니다. 기준은, 실질적인 방해인지, 그리고 그 방해가 비합리적인지입니다. Public Nuisance는 불특정 다수의 공통된 권리를 방해하는 경우로, 원칙적으로 검찰이 제소하거나, 특별한 손해를 입은 개인이 제소할 수 있습니다. 구제수단은 금지명령과 손해배상입니다. Boomer v. Atlantic Cement 사건에서는 공장을 멈추는 대신 영구적 손해배상을 명했습니다. Spur Industries v. Del Webb 사건에서는 먼저 있던 축사가 나중에 들어온 주택가 때문에 문제가 되었는데, 법원은 축사 이전 비용을 주택 개발자에게 부담하게 했습니다. 이것을 Coming to the Nuisance라고 합니다."),
        S("s07", "Vicarious Liability — Respondeat Superior와 Frolic vs Detour",
          "첫째, Vicarious Liability, 사용자 책임입니다. 사용자는 종업원이 업무 범위 안에서 저지른 불법행위에 대해 책임을 집니다. 이것이 Respondeat Superior입니다. 업무 범위인지는 고용된 업무의 성격, 시간과 장소, 사용자의 이익을 위한 것인지로 판단합니다. 사적인 일을 하러 벗어난 것은 Frolic, 사적인 일탈로서 사용자는 책임이 없습니다. 반면 업무로 돌아가는 길에 잠깐 개인적인 볼일을 본 것은 Detour, 우회로 보고 책임을 인정합니다. 사용자는 종업원에게 구상권을 행사할 수 있고, Independent Contractor에 대해서는 원칙적으로 책임이 없지만 위험한 활동을 맡긴 경우처럼 예외가 있습니다."),
        S("s08", "Joint & Several Liability — Contribution vs Indemnity",
          "둘째, Joint and Several Liability, 공동 불법행위자의 연대책임입니다. 여러 사람이 함께 손해를 일으켰다면, 원고는 그중 누구에게라도 전부를 청구할 수 있습니다. 내부적으로는 Contribution, 구상으로 분담합니다. Indemnity는 전액을 다른 사람에게 넘기는 것으로, 사용자 책임에서 종업원이 실제로 책임을 지고 사용자가 대신 배상한 경우처럼 책임의 근거가 다른 경우에 인정됩니다. 그리고 화해 금액은 배상액에서 공제되는데, Pro Tanto인지 Pro Rata인지는 주마다 다릅니다. 함정은, 연대책임이 인정되면 원고가 일부 피고와 화해하더라도 다른 피고에게 나머지를 청구할 수 있다는 점입니다."),
        S("s09", "MBE 3초 오답 소거 루틴",
          "이제 MBE 실전 전략입니다. 3초 만에 오답을 소거하는 루틴을 소개합니다. 첫째, 문제의 마지막 질문을 먼저 읽습니다. 무엇을 묻는지에 따라 봐야 할 요건이 달라집니다. 둘째, 사실관계에서 주인공을 정합니다. 원고와 피고가 누구인지, 그 관계가 무엇인지 확인합니다. 셋째, 지문의 키워드 하나를 잡습니다. Intent, Consent, Foreseeability, Strict Liability처럼 그 문제가 파고드는 요건입니다. 넷째, 선택지에서 극단적인 표현을 지웁니다. 항상, 절대, 반드시 같은 표현은 오답인 경우가 많습니다. 다섯째, 남은 두 개 중에서 예외 조항에 해당하는지 확인합니다."),
        S("s10", "전 범위 치트시트 — 6강 핵심 한 장 요약",
          "전 범위 치트시트입니다. 제1강은 고의 불법행위, Intent와 Transferred Intent, 그리고 Battery, Assault, False Imprisonment, IIED입니다. 제2강은 Trespass와 Conversion, 그리고 다섯 가지 항변입니다. 제3강은 Duty와 Breach, Palsgraf, Learned Hand Formula, Negligence Per Se, Res Ipsa Loquitur입니다. 제4강은 Actual Cause와 Proximate Cause, Eggshell Skull, NIED, 비교과실과 위험의 인수입니다. 제5강은 야생동물, 위험한 활동, 제조물 책임의 세 청구원인과 결함 세 유형입니다. 제6강은 명예훼손과 실제 악의, 사생활 네 유형, Nuisance, 사용자 책임과 연대책임입니다. 이 한 장을 시험 전날 다시 보시면 됩니다."),
        S("s11", "MBE 실전 예제 — 사례 세 가지",
          "실전 예제 세 개입니다. 첫째, A가 B의 집에 불이 난 것을 보고 물을 끼얹어 불을 껐습니다. 그런데 그 물 때문에 B의 비싼 그림이 망가졌습니다. A는 책임을 질까요. A의 행위가 사적 필요에 해당한다면 불법행위 책임은 면제되지만 실제 손해는 배상해야 합니다. 둘째, 신문이 공인인 A에 대해 허위 사실을 보도했습니다. 신문이 그 사실을 진실이라고 합리적으로 믿었고 확인도 충분히 했다면 배상 책임이 있을까요. 공인에 대해서는 실제 악의가 필요하므로 책임이 없습니다. 셋째, 회사의 배달원이 배달 도중 고의로 경쟁사 간판을 망가뜨렸습니다. 회사는 책임을 질까요. 업무와 밀접한 관련이 있는 고의 행위라면 사용자 책임이 인정될 수 있습니다."),
        S("s12", "6강 마무리 — Torts 전체 지도와 감사 인사",
          "여섯 강을 모두 마쳤습니다. Torts의 지도를 다시 그려 봅니다. 고의 불법행위, 과실, 엄격책임과 제조물, 명예훼손과 사생활, 그리고 사용자 책임과 공동 책임. 모든 문제는 요건에서 출발하고 예외에서 갈립니다. 오늘 배운 세 가지를 꼭 기억하세요. 첫째, 고의는 Purpose 또는 Substantial Certainty입니다. 둘째, 과실은 Duty, Breach, Causation, Damages의 네 요건입니다. 셋째, 엄격책임은 상업적 공급자와 결함에서 시작합니다. 치트시트 PDF와 각 강의 슬라이드 PDF를 함께 보고 실제 기출로 연습하시길 권합니다. 긴 시간 함께해 주셔서 감사합니다. KAIST 창업원 최명재였습니다."),
    ],
}
