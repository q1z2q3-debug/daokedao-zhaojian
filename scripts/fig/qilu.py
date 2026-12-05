# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("四歧路图：四条路，各从一句真话拐弯", "qilu")

rows = [("压制", "离念", "胸紧・话冷・一停即炸", "停三天，念头松还是炸"),
        ("追境", "求证", "加时加座，只求坐得好", "求坐得好，还是求看得清"),
        ("以定代慧", "得定", "座上清净，座下照旧", "出定遇境，火慢没慢"),
        ("以空废戒", "见空", "以「无住」替人开门", "谁受损，你安不安")]
Y0, RH = 100, 62
for i, (a, b, c, d) in enumerate(rows):
    y = Y0 + i * (RH + 8)
    f.rect(88, y, 74, RH, OCH if i == 3 else BR, P, 1.1 if i == 3 else 0.9)
    f.t(125, y + 26, a, 10.5, INK)
    f.t(125, y + 44, "起于「" + b + "」", 8, LG)
    f.rect(166, y, 226, RH, BR, P, 0.9, "4,3")
    f.t(178, y + 26, c, 9, INK, 'start')
    f.rect(396, y, 274, RH, BR, P, 0.9, "4,3")
    f.t(408, y + 34, "判据｜" + d, 9, BR, 'start')

f.t(88, 392, "次序常是：追境 → 求定 → 以定代慧 → 以空补洞", 9.5, LG, 'start')
f.t(88, 412, "认出这条链，就能在第一步停住", 9.5, LG, 'start')

f.concl("岔路不是坏人走的，是用功的人才走的")
print(f.save("docs/assets"))
