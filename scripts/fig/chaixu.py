# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("拆序图：先名、后账、后受；与三种拆错", "chaixu")

BW, BH, Y = 168, 50, 112
xs = [88, 292, 496]
steps = [("一　拆名", "想：换一格名字", OCH), ("二　查账", "识：举三个反例", BR), ("三　知受", "受：只知，不改", BR)]
for i, (n, g, c) in enumerate(steps):
    x = xs[i]
    f.rect(x, Y, BW, BH, c, P, 1.2 if i == 0 else 1.0)
    f.t(x + BW / 2, Y + 23, n, 12, INK, 'middle', 1)
    f.t(x + BW / 2, Y + 40, g, 9, LG)
    if i < 2:
        f.arr(x + BW + 4, Y + 25, xs[i + 1] - 4, Y + 25)

f.t(88, Y - 12, "次序", 9, LG, 'start')
f.t(88, Y + BH + 22, "名可改　账可查　受只能知", 9.5, BR, 'start')

# 三种拆错
WY = 250
wrong = [(0, "只拆名不查账", "句句是空，事事要赢 → 滑", "越空，越经不起一句具体的话"),
         (1, "账拆过头", "连相续与责任一并否认 → 乱", "无我拆的是常一主宰，不是因果"),
         (2, "先拆受", "压到没感觉 → 木", "真舍是松，假舍是木")]
for i, t1, t2, t3 in wrong:
    x = xs[i]
    f.rect(x, WY, BW + 40, 74, LG, P, 0.9, "4,3")
    f.t(x + (BW + 40) / 2, WY + 20, t1, 10.5, INK)
    f.t(x + (BW + 40) / 2, WY + 38, t2, 9, OCH)
    f.t(x + (BW + 40) / 2, WY + 56, t3, 8.5, LG)
    f.line(x + (BW + 40) / 2, Y + BH + 34, x + (BW + 40) / 2, WY - 6, LINE, 0.8, "2,3")

f.t(88, 348, "三错同源：都想跳过「名」这一步，直接处理结果", 10, BR, 'start')

f.concl("拆错不在拆得少，在次序反了；先动受者，多成木")
print(f.save("docs/assets"))
