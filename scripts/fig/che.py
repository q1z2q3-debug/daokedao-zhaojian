# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("车喻图：七支各非车，合聚假名车", "che")

parts = ["辐", "毂", "辕", "轴", "轭", "辋"]
BW, GAP, Y = 84, 16, 128
X0 = 96
for i, p in enumerate(parts):
    x = X0 + i * (BW + GAP)
    f.rect(x, Y, BW, 46, BR, P, 1.0)
    f.t(x + BW / 2, Y + 24, p, 14, INK, 'middle', 1)
    f.t(x + BW / 2, Y + 40, "非车", 8.5, LG)

f.t(96, Y - 12, "一一推求：六件之中，无一是车", 9.5, LG, 'start')

# 括号汇合
lx, rx = X0 + 12, X0 + 5 * (BW + GAP) + BW - 12
f.line(lx, Y + 62, lx, Y + 78, LINE, 1.0)
f.line(rx, Y + 62, rx, Y + 78, LINE, 1.0)
f.line(lx, Y + 78, rx, Y + 78, LINE, 1.0)
f.arr((lx + rx) / 2, Y + 80, (lx + rx) / 2, Y + 104)

f.rect(240, Y + 106, 260, 44, OCH, P, 1.2)
f.t(370, Y + 128, "合聚假名车", 14, INK, 'middle', 1)
f.t(370, Y + 144, "假名有，非实有", 8.5, LG)

# 两边：不即 / 不离
f.rect(96, 320, 250, 64, BR, P, 0.9, "4,3")
f.t(221, 342, "不即：六件各非车", 10.5, INK)
f.t(221, 362, "破常见——找不到一个「车」", 9, LG)

f.rect(414, 320, 250, 64, BR, P, 0.9, "4,3")
f.t(539, 342, "不离：离六件亦无车", 10.5, INK)
f.t(539, 362, "破断见——不能说「没有车」", 9, LG)

f.line(346, 336, 414, 336, LINE, 0.9, "2,3")
f.t(380, 330, "两边不落", 8.5, LG)

f.concl("「我」是给这一堆相续起的名字：好用，但不是实体")
print(f.save("docs/assets"))
