# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("退相图：急退、缓退、暗退，与一条归路", "tui")

rows = [("急退", "忽然坐不住，一坐就烦", "减到五分钟，只守「每天一次」"),
        ("缓退", "功夫淡了，话多火起", "把最小那一门捡回来"),
        ("暗退", "座上更好，座下更糟", "查两件：认过错？收过尾？")]
Y = [100, 176, 252]
for i, (t1, t2, t3) in enumerate(rows):
    y = Y[i]
    f.rect(96, y, 250, 68, BR, P, 0.9, "4,3")
    f.t(108, y + 22, t1, 11.5, INK, 'start', 1)
    f.t(108, y + 40, t2, 9, LG, 'start')
    f.t(108, y + 56, "→ " + t3, 8.2, BR, 'start')
    f.arr(352, y + 29, 400, 190)

f.rect(404, 124, 244, 136, OCH, P, 1.2)
f.t(526, 152, "归路只一条", 11, LG, 'middle', 1)
f.t(526, 182, "回到最粗的那一件", 13, OCH, 'middle', 1)
f.t(526, 210, "坐三息　吃一口", 9.5, LG)
f.t(526, 228, "说一句　收一次尾", 9.5, LG)
f.t(526, 248, "粗的做成，细的自会回来", 8.5, BR)

f.t(96, 344, "退不是失败，是相；退而不接，才成退失", 9.5, BR, 'start')

f.concl("退时别回到决心，只回到今天最粗的一件事")
print(f.save("docs/assets"))
