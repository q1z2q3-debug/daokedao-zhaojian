# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("断与接图：三处常见断，一条补法", "jiexu")

breaks = [("晨起破", "第一念给了手机", "下一次起身：坐三息"),
          ("食破", "忙到没吃好", "下一餐第一口：停一下"),
          ("眠破", "刷屏到十二点", "躺下：知息十次")]
Y = [110, 190, 270]
for i, (t1, t2, t3) in enumerate(breaks):
    y = Y[i]
    f.rect(96, y, 210, 62, BR, P, 0.9, "4,3")
    f.t(106, y + 22, t1, 11, INK, 'start', 1)
    f.t(106, y + 40, t2, 9, LG, 'start')
    f.t(106, y + 56, "→ " + t3, 8.5, BR, 'start')
    f.arr(312, y + 31, 400, 210)

f.rect(404, 128, 240, 140, OCH, P, 1.2)
f.t(524, 158, "补法只一条", 12, INK, 'middle', 2)
f.t(524, 186, "回到当下这一门", 13, OCH, 'middle', 1)
f.t(524, 214, "不等明天", 9.5, LG)
f.t(524, 232, "不补昨天", 9.5, LG)
f.t(524, 250, "六门随时可再进", 9.5, LG)

f.t(96, 356, "「全或无」是修行里最普遍的一种自伤：做不到全部，就等于没做", 9.5, BR, 'start')

f.concl("断了接上，比不断更算功夫")
print(f.save("docs/assets"))
