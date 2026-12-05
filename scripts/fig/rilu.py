# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("三学一日图：晨划界、昼站住、暮看穿", "rilu")

Y = 150
f.line(90, Y + 70, 670, Y + 70, BR, 1.0)

segs = [("晨", "划界", "戒", "定今日一条界", "一句话、一个动作"),
        ("昼", "站住", "定", "三次一分钟，只知息", "等电梯、红灯、开会前"),
        ("暮", "看穿", "慧", "三问回看最堵一事", "是什么·怎么来·往哪儿去")]
X = [96, 292, 488]
for i, (t1, t2, san, d1, d2) in enumerate(segs):
    x = X[i]
    f.rect(x - 6, Y + 26, 168, 132, BR, P, 0.8, "4,3")
    f.dot(x + 8, Y + 70, 5, OCH if i == 2 else INK)
    f.t(x + 8, Y + 44, t1, 13, INK, 'start', 1)
    f.t(x + 8, Y + 100, t2, 12, INK, 'start', 1)
    f.t(x + 60, Y + 44, "（%s）" % san, 9.5, LG, 'start')
    f.t(x + 8, Y + 120, d1, 9, LG, 'start')
    f.t(x + 8, Y + 136, d2, 9, LG, 'start')

f.t(96, Y + 190, "三段各一句，不求全；一段做成就够本日", 9.5, LG, 'start')
f.line(96, Y + 204, 664, Y + 204, LINE, 0.8, "2,3")
f.t(96, Y + 224, "查（八正道之三次校准）与修（此三段）各一遍，才算完整", 9.5, BR, 'start')

f.concl("守住一处，站住一刻，看穿一件——今天就成了")
print(f.save("docs/assets"))
