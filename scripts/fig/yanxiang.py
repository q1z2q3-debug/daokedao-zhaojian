# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("验相三判据图：三闸同过，才算验相", "yanxiang")

gates = [("闸一", "可复现", "同一条件再现一次", "只现一次：偶然"),
         ("闸二", "随缘起落", "来知来，走知走", "久住不散：做成了物"),
         ("闸三", "下座更松", "话少·火慢·人宽", "座下更紧：受蕴的糖")]
Y = 132
f.rect(80, Y, 76, 56, BR, P, 1.0)
f.t(118, Y + 24, "现象", 11, INK)
f.t(118, Y + 42, "身·心·境", 8.5, LG)

X = [190, 318, 446]
for i, (n, t1, t2, bad) in enumerate(gates):
    x = X[i]
    f.rect(x, Y - 14, 86, 92, OCH if i == 2 else BR, P, 1.2 if i == 2 else 1.0)
    f.t(x + 43, Y + 4, n, 8.5, LG)
    f.t(x + 43, Y + 24, t1, 11, INK)
    f.t(x + 43, Y + 42, t2, 8.5, LG)
    f.t(x + 43, Y + 66, "× " + bad, 8.2, BR)
    if i == 0:
        f.arr(160, Y + 28, x - 4, Y + 28)
    else:
        f.arr(X[i - 1] + 90, Y + 28, x - 4, Y + 28)

f.rect(566, Y, 90, 56, OCH, P, 1.2)
f.t(611, Y + 24, "验相", 12.5, INK)
f.t(611, Y + 42, "可记一行", 8.5, LG)
f.arr(536, Y + 28, 562, Y + 28)

f.t(96, 268, "三闸是「与」不是「或」：过两闸，只叫好现象", 9.5, LG, 'start')
f.t(96, 288, "严的理由只有一个：错认一次，常要三年才肯回头", 9.5, BR, 'start')

f.line(96, 316, 668, 316, LINE, 0.8, "2,3")
f.t(96, 338, "境内三判既过，仍要守住一句：", 9.5, LG, 'start')
f.t(96, 360, "不作圣心，名善境界；若作圣解，即受群邪", 11, INK, 'start')

f.concl("境界是天气，不是地方——看得见天气的人，还在路上")
print(f.save("docs/assets"))
