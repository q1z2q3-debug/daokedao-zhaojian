# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("一日六时图：六道门，一句功课，一处分寸", "liushi")

cells = [
    ("晨起", "坐三息，再下床", "十五分内不碰手机"),
    ("食", "第一口，放下筷子", "七分饱，不在情绪里吃"),
    ("语", "出口前三问", "今日忍回一句"),
    ("作", "只写一件必须做完", "做完收尾，不留明天"),
    ("暮", "三问回看最堵一事", "只问，不判"),
    ("眠", "知息十次", "不复盘、不刷屏"),
]
X = [96, 292, 488]
BW, BH = 176, 82
rows = [(112, [0, 1, 2]), (268, [3, 4, 5])]
for y, idx in rows:
    for pos, i in enumerate(idx):
        x = X[pos]
        f.rect(x, y, BW, BH, BR, P, 1.0)
        f.t(x + 10, y + 24, cells[i][0], 12.5, INK, 'start', 1)
        f.t(x + 10, y + 46, cells[i][1], 9.5, INK, 'start')
        f.t(x + 10, y + 66, cells[i][2], 8.5, LG, 'start')

# 蛇形箭头
f.arr(96 + BW + 4, 112 + 41, 292 - 4, 112 + 41)
f.arr(292 + BW + 4, 112 + 41, 488 - 4, 112 + 41)
f.path(f"M {488 + BW/2} {112 + BH + 4} L {488 + BW/2} 240 L {96 + BW/2} 240", BR, P, 1.0)
f.arr(488 + BW / 2, 240, 96 + BW / 2 + 2, 240)
f.arr(96 + BW / 2, 236, 96 + BW / 2, 268 - 4)

f.t(96, 380, "六段不必按钟点，跟着生活走；一段做成，本日即成", 9.5, LG, 'start')
f.t(96, 400, "每段只一句功课、一处分寸——多了记不住，记不住等于没有", 9.5, BR, 'start')

f.concl("六时不是六段功课，是六道门；门开着，随时能进")
print(f.save("docs/assets"))
