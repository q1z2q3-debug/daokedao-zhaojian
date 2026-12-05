# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("止观病四层：身调・息缓・心明・见正", "zhibing")

layers = [("身", "胀气・头紧・失眠・心悸", "减时・松肩・饭后一小时"),
          ("息", "憋气・气短・胸闷发晕", "不加压，改自然呼吸"),
          ("心", "沉・掉・空落・燥", "四种四治，不可一法治四"),
          ("见", "增上慢・未得谓得・以凡滥圣", "须人来指，自看不出")]
Y0, RH = 98, 66
for i, (a, b, c) in enumerate(layers):
    y = Y0 + i * (RH + 10)
    f.rect(88, y, 52, RH, OCH if i == 3 else BR, P, 1.1 if i == 3 else 0.9)
    f.t(114, y + 30, a, 13, INK)
    f.t(114, y + 50, "层" + "一二三四"[i], 7.5, LG)
    f.rect(148, y, 258, RH, BR, P, 0.9, "4,3")
    f.t(160, y + 30, b, 9, INK, 'start')
    f.rect(414, y, 250, RH, BR, P, 0.9, "4,3")
    f.t(426, y + 30, "治｜" + c, 8.8, BR, 'start')
    f.arr(400, y + 33, 410, y + 33)

f.t(88, 408, "四层任一层拖过两周，都该停下来看看", 9.5, LG, 'start')
f.t(88, 428, "红线：胸闷胸痛心悸・失眠逾两周・持续低落或自伤念头 → 先就医", 9, BR, 'start')

f.concl("身能调、息能缓、心能明，见只能靠人指")
print(f.save("docs/assets"))
