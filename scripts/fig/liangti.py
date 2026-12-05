# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("两梯对位图：六门偏调心，十六事偏观息", "liangti")

L = ["数", "随", "止", "观", "还", "净"]
R = ["知入", "知出", "知长短", "知遍身", "除身行", "受喜", "受乐", "受诸心行",
     "心作喜", "心作摄", "心作解脱", "观无常", "观出散", "观离欲", "观灭", "观弃舍"]
# 左梯
f.t(150, 96, "六妙门（调心）", 9.5, LG)
f.t(430, 96, "十六特胜（观息）", 9.5, LG)
for i, n in enumerate(L):
    y = 108 + i * 46
    f.rect(112, y, 76, 32, BR, P, 0.9)
    f.t(150, y + 21, n, 11, INK)
for i, n in enumerate(R):
    y = 112 + i * 19
    f.rect(392, y, 100, 15, BR, P, 0.7)
    f.t(442, y + 11, n, 7.5, INK)
# 对位连线条（仅前半）
pairs = [(0, 0, 1), (1, 2, 3), (2, 4, 4)]
for li, ri0, ri1 in pairs:
    y1 = 126 + li * 46
    f.line(190, y1, 390, 112 + ri0 * 19 + 7, OCH, 1.0)
    if ri1 > ri0:
        f.line(190, y1 + 6, 390, 112 + ri1 * 19 + 7, OCH, 1.0)

f.t(112, 396, "门是路，不是阶：说「我在第三门」的，已把路走成阶", 9, INK, 'start')
f.t(112, 414, "事是刀，不是楼：前五事一口气可走完", 9, INK, 'start')

f.t(112, 434, "可对者只在前半，往后各走各的；此配为本书所配，非一家定说", 8, BR, 'start')

f.concl("两梯走到后半程，是同一处——能所俱寂")
print(f.save("docs/assets"))
