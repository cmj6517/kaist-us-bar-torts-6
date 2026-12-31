# -*- coding: utf-8 -*-
"""제4강 — 과실 불법행위 II: 인과관계·손해배상·항변"""
from scripts_data import S

LECTURE = {
    "no": 4,
    "tag": "제4강",
    "title": "과실 불법행위 II: 인과관계·손해배상·항변",
    "subtitle": "Actual Cause(But-For·Substantial Factor) · Alternative Liability(Summers v. Tice) · Proximate Cause(Foreseeability) · Eggshell Skull Rule · Intervening vs Superseding Cause · Damages(Collateral Source Rule·Mitigation) · NIED(Zone of Danger vs Bystander) · Contributory·Last Clear Chance·Comparative·Assumption of Risk",
    "slides": [
        S("s01", "표지 — 과실 불법행위 II: 인과관계·손해배상·항변 제4강",
          "여러분, 네 번째 시간입니다. KAIST 창업원 최명재입니다. 제3강에서 Duty와 Breach를 다뤘으니, 오늘은 과실의 나머지 절반, 인과관계와 손해배상, 그리고 항변입니다. 의무가 있어도 인과관계가 끊기면 책임은 없습니다. 순서는 이렇습니다. Actual Cause와 Proximate Cause, Eggshell Skull Rule, Collateral Source Rule, NIED, 그리고 비교과실과 위험의 인수를 봅니다. 슬라이드 PDF는 강의 페이지에서 내려받을 수 있습니다. 제4강을 시작하겠습니다."),
        S("s02", "Actual Cause — But-For Test와 Substantial Factor",
          "먼저 Actual Cause, 사실적 인과관계입니다. 가장 기본은 But-For Test입니다. 피고의 행위가 없었다면 원고의 손해가 발생하지 않았을까요. 피고의 행위가 없어도 손해가 생겼을 것이라면 사실적 인과관계가 없습니다. 그런데 원인이 여럿일 때는 But-For가 통하지 않을 수 있습니다. 그때 사용하는 것이 Substantial Factor Test, 중대한 원인 기준입니다. 피고의 행위가 손해에 실질적으로 기여했다면 인과관계를 인정합니다. 먼저 But-For를 적용하고, 원인이 여럿이면 Substantial Factor로 넘어갑니다."),
        S("s03", "Alternative Liability — Summers v. Tice",
          "원인을 특정할 수 없을 때의 특별한 법리가 있습니다. Summers v. Tice 사건이 대표적입니다. 두 사냥꾼이 각각 총을 쐈고, 그중 한 발이 원고의 눈에 맞았습니다. 둘 중 누가 쐈는지는 알 수 없었습니다. 법원은 두 사람 모두에게 책임을 물렸습니다. 각자 과실이 있었고, 원고는 누가 쐈는지 증명할 방법이 없으며, 피고들은 서로에게 책임을 돌릴 수 있기 때문입니다. 이 법리가 Alternative Liability입니다. 요건은, 피고들이 모두 과실이 있었고 그중 한 명이 원인이지만 특정할 수 없는 경우입니다. Sindell v. Abbott 사건에서는 시장 점유율에 따라 책임을 나누는 Market Share Liability도 인정되었습니다."),
        S("s04", "Proximate Cause — 예견 가능성과 위험의 범위",
          "다음은 Proximate Cause, 법적 인과관계입니다. 질문은 하나입니다. 이 손해가 그 위험의 범위 안에 있는가. 그리고 그 결과가 예견 가능한가. 기준은 직접적 원인인가, 결과가 예측 가능한가, 위험의 범위 안에 있는가입니다. MBE에서는 보통, 피고의 과실이 만든 위험의 종류에 속하는 손해인지를 봅니다. 예를 들어 과속한 차가 보행자를 친 것은 위험의 범위 안입니다. 그러나 과속운전 때문에 길가에 있던 사람이 놀라 넘어져 다쳤다면, 그 손해가 예견 가능한지는 별개의 문제입니다. 결과의 발생 방식이 다르더라도 손해의 종류가 예견되면 책임이 있습니다. 반대로 손해의 종류 자체가 전혀 예상 밖이면 책임이 없습니다."),
        S("s05", "Eggshell Skull Rule & Intervening vs Superseding Cause",
          "두 가지 규칙을 더 봅니다. 첫째, Eggshell Skull Rule, 달걀 껍질 머리 원칙입니다. 원고가 특별히 약한 체질이었다는 이유로 배상액을 깎을 수 없다는 것입니다. 둘째, Intervening Cause, 개입 원인입니다. 피고의 과실 이후에 다른 사건이 끼어들었을 때, 그것이 책임을 끊는가입니다. 기준은 예견 가능성입니다. 구조를 시도하다 다치는 것, 의료 사고, 후속 사고는 통상 예견되는 개입 원인입니다. 반면 제3자의 범죄 행위나 천재지변처럼 전혀 예견할 수 없는 개입은 Superseding Cause, 대체 원인이 되어 책임을 끊습니다. 다만 피고의 과실이 그 위험을 만들었다면 책임은 이어집니다. "),
        S("s06", "Damages — 배상의 범위와 Collateral Source Rule",
          "이제 과실의 네 번째 요건, Damages입니다. 과실에서는 손해가 반드시 증명되어야 합니다. 명목적 배상은 없습니다. 배상은 두 가지로 나뉩니다. Special Damages는 의료비와 일실수입처럼 계산이 되는 경제적 손해이고, General Damages는 통증이나 정신적 고통처럼 비경제적 손해입니다. Punitive Damages, 징벌적 배상은 고의나 무모한 행위가 있는 경우에만 가능하며, 단순 과실에는 허용되지 않습니다. 첫째, Mitigation, 손해 경감 의무입니다. 원고는 합리적으로 손해를 줄이기 위해 노력해야 하고, 그렇지 않은 부분은 배상받지 못합니다. 둘째, Collateral Source Rule입니다. 원고가 보험으로 보상을 받았더라도 배상액에서 공제하지 않습니다. "),
        S("s07", "NIED — Zone of Danger vs Bystander",
          "다음은 NIED, Negligent Infliction of Emotional Distress입니다. 과실로 정신적 고통을 입은 경우입니다. 기준은 크게 두 가지입니다. 첫째, Zone of Danger, 위험 지대 기준입니다. 원고가 사고로 다칠 위험에 노출된 사람이어야 합니다. 가까이서 사고를 목격했지만 위험 지대 밖에 있었다면 성립하지 않습니다. 둘째, Bystander 기준입니다. 사고를 목격한 사람이 원고의 가족처럼 밀접한 관계이고, 사고 현장에서 가까이 지켜보았으며, 충격으로 심각한 정신적 고통을 입은 경우입니다. 함정은, 뉴스를 보거나 나중에 알게 된 경우는 해당되지 않는다는 점입니다. 그리고 다수의 주는 신체 증상이 동반되어야 한다는 요건을 두기도 합니다. "),
        S("s08", "Defenses I — Contributory Negligence & Last Clear Chance",
          "이제 항변입니다. 첫째, Contributory Negligence, 기여 과실입니다. 전통적인 규칙에서는 원고의 과실이 조금이라도 있으면 배상을 전혀 받지 못합니다. 완전 항변입니다. 이 냉혹한 결과를 완화하는 법리가 Last Clear Chance, 마지막 회피 기회입니다. 원고가 부주의했더라도, 피고에게 그 사고를 피할 마지막 기회가 있었다면 피고가 책임을 진다는 것입니다. 그래서 원고가 무모하게 행동했더라도 피고가 그것을 보고 피할 수 있었다면, 기여 과실은 항변이 되지 않습니다. 다만 이 법리는 피고에게 실제로 회피할 기회가 있었을 때만 적용됩니다. "),
        S("s09", "Defenses II — Comparative Negligence & Assumption of Risk",
          "둘째, Comparative Negligence, 비교과실입니다. 현대의 대다수 주는 기여 과실을 대체하여 비교과실을 씁니다. 두 가지 방식이 있습니다. Pure Comparative는 원고가 90퍼센트 잘못이어도 남은 10퍼센트를 받습니다. Modified Comparative는 원고의 과실이 50퍼센트 이하일 때만 배상을 받습니다. 50퍼센트일 때 받지 못하게 하는지, 받는지는 주마다 다르므로 문제의 조건을 잘 읽어야 합니다. 셋째, Assumption of Risk, 위험의 인수입니다. 요건은, 위험을 실제로 알고 있었고, 자발적으로 그 위험을 감수했다는 것입니다. 계약으로 하는 것이 Express assumption이고, 행동으로 하는 것이 Implied assumption입니다. 그리고 합리적이지 않은 위험 감수는 비교과실로 흡수됩니다. "),
        S("s10", "MBE 함정 — 인과관계·배상·항변 여섯 가지",
          "제4강의 MBE 함정을 정리합니다. 첫째, But-For가 통하지 않을 때 Substantial Factor를 쓴다는 점입니다. 둘째, Alternative Liability는 피고들이 모두 과실이 있고 원인을 특정할 수 없을 때입니다. 셋째, Proximate Cause에서는 손해의 종류가 예견 가능한지를 봅니다. 넷째, Collateral Source Rule은 배상액에서 공제하지 않는다는 점입니다. 다섯째, Last Clear Chance는 기여 과실 체계에서만 의미가 있습니다. 여섯째, Assumption of Risk는 위험을 실제로 알고 자발적으로 감수했는지가 핵심입니다. 이 여섯 가지를 표로 정리해 두었습니다. 문제를 읽을 때 어느 함정인지 먼저 생각해 보세요."),
        S("s11", "종합 사례 퀴즈 — 인과관계·대안책임·비교과실",
          "사례 세 개로 확인하겠습니다. 첫째, A가 제한속도를 넘어 운전했고 그 시간에 B가 갑자기 도로에 뛰어들었습니다. 그런데 A가 제한속도를 지켰더라도 B를 피할 수는 없었을 수 있습니다. 그러면 인과관계가 부정됩니다. 둘째, A와 B가 모두 부주의하게 총을 쐈고 누가 원인인지 특정할 수 없습니다. Summers v. Tice의 Alternative Liability에 따라 두 사람 모두 책임을 집니다. 셋째, 원고의 손해가 총 1억이고 원고의 과실이 30퍼센트이며, 그 주는 Modified Comparative이고 50퍼센트 이하이면 배상받습니다. 원고는 7천만을 받습니다. 이상입니다."),
        S("s12", "제4강 정리 & 다음 강 예고",
          "제4강을 정리하겠습니다. 인과관계는 Actual Cause와 Proximate Cause로 나뉘고, 원인을 특정할 수 없으면 Alternative Liability입니다. 손해배상은 Special과 General, 징벌적 배상은 무모한 행위에만 가능하며, Collateral Source Rule과 Mitigation이 적용됩니다. NIED는 위험 지대 또는 Bystander 기준으로 판단합니다. 항변은 Contributory Negligence, Last Clear Chance, Comparative Negligence, Assumption of Risk입니다. 다음 제5강은 Strict Liability와 Products Liability, 엄격책임과 제조물 책임입니다. 동물과 위험한 활동, 그리고 제조물 결함의 세 유형을 다룹니다. 수고하셨습니다."),
    ],
}
