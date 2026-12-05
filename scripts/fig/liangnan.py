# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("两难图：常见、断见，与不即不离", "liangnan")

# 两边
f.rect(80, 110, 190, 96, BR, P, 1.0)
f.t(175, 136, "常见", 15, INK, 'middle', 2)
f.t(175, 158, "留一个不变的主体", 9, LG)
f.t(175, 176, "真我·本我·觉性", 9, LG)
f.t(175, 196, "病：修行变成养我", 8.5, LG)

f.rect(490, 110, 190, 96, BR, P, 1.0)
f.t(585, 136, "断见", 15, INK, 'middle', 2)
f.t(585, 158, "一切无常，索性说没有", 9, LG)
f.t(585, 176, "无我·无因果·无责任", 9, LG)
f.t(585, 196, "病：修行一并取消", 8.5, LG)

# 中道
f.line(380, 96, 380, 300, OCH, 1.4)
f.t(380, 90, "不一不异", 11, OCH, 'middle', 2)
f.t(380, 316, "中道", 10, OCH)

# 两喻
f.rect(250, 348, 120, 44, BR, P, 0.9)
f.t(310, 368, "车喻", 11, INK)
f.t(310, 384, "破「即」", 8.5, LG)
f.arr(310, 344, 340, 300)

f.rect(420, 348, 120, 44, BR, P, 0.9)
f.t(480, 368, "火喻", 11, INK)
f.t(480, 384, "破「异」", 8.5, LG)
f.arr(480, 344, 420, 300)

f.t(96, 236, "两问皆默然：不是不知道，是两答皆错", 9.5, LG, 'start')
f.t(96, 256, "问题预设了「我」是一样东西；它本来不是东西", 9.5, BR, 'start')

f.concl("无我拆的是主人，不是账本；没有主人，账照记")
print(f.save("docs/assets"))
