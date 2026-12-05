# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("三学互摄图：戒·定·慧，一面三事", "sanxue")

# 三个节点（三角）
R = 46
nodes = {"戒": (380, 130, "地", "不做什么"), "定": (250, 300, "水", "心不散"), "慧": (510, 300, "灯", "看得清")}
for n, (x, y, m, g) in nodes.items():
    f.ring(x, y, R, OCH if n == "慧" else BR, 1.2)
    f.t(x, y - 2, n, 20, INK, 'middle', 2)
    f.t(x, y + 22, m, 9.5, LG)
    f.t(x, y + 36, g, 8.5, LG)

# 互摄双箭头
pairs = [((380, 176), (250, 254), "戒摄定"), ((380, 176), (510, 254), "戒摄慧"), ((296, 306), (464, 306), "定慧相资")]
for (x1, y1), (x2, y2), lab in pairs:
    f.arr(x1, y1, x2, y2, BR, 0.9)
    f.arr(x2, y2, x1, y1, BR, 0.9)
    f.t((x1 + x2) / 2, (y1 + y2) / 2 - 8, lab, 8.5, LG)

f.t(380, 232, "同一念中，三面俱现", 10.5, OCH)
f.t(380, 250, "（分开说为修，合起来才是活）", 8.5, LG)

# 三病
f.t(96, 392, "缺一面，另两面变形：无慧之戒生慢　无戒之定生险　无定之慧生滑", 9.5, BR, 'start')
f.line(96, 404, 668, 404, LINE, 0.8, "2,3")

f.concl("三学不是三门功课，是一件事的三面")
print(f.save("docs/assets"))
