# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("次第图：一线九站", "cidi")

# 一条线，九站
xs = [86, 160, 234, 308, 382, 456, 530, 604, 678]
stations = [
    ("数", "拴在气上", "卷一"),
    ("随", "松一寸跟走", "卷一"),
    ("止", "站住", "卷一"),
    ("观", "回头看", "卷三"),
    ("照", "见它自散", "卷四"),
    ("空", "散亦不执", "卷四"),
    ("度", "挪开一步", "卷五"),
    ("愿", "不肯只为己", "卷五"),
    ("行", "排进今天", "卷六"),
]

Y = 232
f.line(xs[0], Y, xs[-1], Y, BR, 1.2)

for i, (n, gloss, juan) in enumerate(stations):
    x = xs[i]
    f.dot(x, Y, 4.5, INK if i != 4 else OCH)
    f.t(x, Y - 30, n, 16, INK if i != 4 else OCH, 'middle', 2)
    f.t(x, Y + 26, gloss, 9.5, LG)
    f.t(x, Y + 44, juan, 8.5, LG)

# 一圈：从「行」回到「数」
f.path(f"M {xs[-1]} {Y+70} C {xs[-1]} {Y+120}, {xs[0]} {Y+120}, {xs[0]} {Y+70}", BR, P, 1.0, "5,4")
f.arr(xs[0] + 2, Y + 78, xs[0] + 2, Y + 62)
f.t(382, Y + 142, "一圈走完，第二日从「数」重开", 9.5, LG)

# 三处分界
for i, lab in [(2, "止观分界"), (4, "照见分界"), (6, "度愿分界")]:
    x = (xs[i] + xs[i + 1]) / 2
    f.line(x, 150, x, 400, LINE, 0.8, "2,3")
    f.t(x, 142, lab, 8.5, LG)

f.line(100, 398, 700, 398, LINE, 0.8, "2,3")
f.t(100, 414, "站非阶位：一格一格往上数的是阶位，回到起点重走的是这一圈", 9, LG, 'start')

f.concl("九站不是九个台阶，是一条可以一日走完的回路")
print(f.save("docs/assets"))
