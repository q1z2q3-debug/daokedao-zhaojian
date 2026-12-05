# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("三缝图：受想行识，三处接缝", "feng")

BW, BH, Y = 118, 54, 128
xs = [96, 254, 412, 570]
items = [("受", "苦·乐·舍", "先到"), ("想", "取相立名", "后到"), ("行", "造作趋避", ""), ("识", "了别记账", "")]
for i, (n, g, tag) in enumerate(items):
    x = xs[i]
    f.rect(x, Y, BW, BH, BR, P, 1.0)
    f.t(x + BW / 2, Y + 26, n, 17, INK, 'middle', 2)
    f.t(x + BW / 2, Y + 44, g, 9, LG)
    if tag:
        f.t(x + BW / 2, Y - 10, tag, 9, OCH if i == 1 else LG)

# 三处接缝
joints = [(xs[0] + BW, xs[1], "一缝", "名配感觉"), (xs[1] + BW, xs[2], "二缝", "名配动作"), (xs[2] + BW, xs[3], "三缝", "动作记账")]
for a, b, name, gloss in joints:
    my = Y + BH / 2
    f.line(a, my, b, my, BR, 1.0)
    f.gap((a + b) / 2 - 9, my, (a + b) / 2 + 9, my, 7)
    f.t((a + b) / 2, Y - 10, name, 9.5, LG)

# 可下手处
f.arr(246, Y + BH + 56, 246, Y + BH + 8)
f.t(254, Y + BH + 74, "最先可下手：这一缝，换一个字", 9.5, OCH, 'start')

f.t(96, 300, "三针俱全，不过一秒；看不见，不是没有，是从没觉得需要看", 10, LG, 'start')
f.line(96, 316, 668, 316, LINE, 0.8, "2,3")
f.t(96, 336, "受是果，不是因——只能知，不能改；名是唯一「有内容、可改」的一针", 10, BR, 'start')

f.concl("缝不是错，缝得看不见才是问题")
print(f.save("docs/assets"))
