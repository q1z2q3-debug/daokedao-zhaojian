# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("纲格图：六卷十六格", "gangge")

cols = [("卷一", "命"), ("卷二", "我"), ("卷三", "观"), ("卷四", "空"), ("卷五", "愿"), ("卷六", "行")]
rows = [("见", "看得见"), ("修", "坐上的"), ("行", "日里的"), ("证", "验与歧路")]
X0, CW, GAP, RH = 96, 92, 9, 68
YC = {"见": 92, "修": 172, "行": 252, "证": 332}

for i, (j, one) in enumerate(cols):
    x = X0 + i * (CW + GAP) + CW / 2
    f.t(x, 84, j, 11, INK, 'middle', 1)
    f.t(x, 98, one, 9, LG)

for k, gloss in rows:
    y = YC[k]
    f.t(84, y + 24, k, 12, INK, 'end', 2)
    f.t(84, y + 40, gloss, 8.5, LG, 'end')

def cell(col, row, n, lines, emph=False, dashed=False, mark=None):
    x = X0 + col * (CW + GAP)
    y = YC[row]
    st = OCH if emph else (LG if dashed else BR)
    f.rect(x, y, CW, RH, st, P, 1.2 if emph else 0.9, "4,3" if dashed else None)
    f.t(x + CW / 2, y + 20, n, 10.5, INK if not dashed else LG)
    yy = y + 35
    for ln in lines:
        f.t(x + CW / 2, yy, ln, 8.3, LG)
        yy += 12
    if mark:
        f.t(x + CW / 2, y + 60, mark, 8.5, BR)

cell(0, "见", "3 章", ["生命几何", "呼吸·观呼吸"])
cell(1, "见", "2 章", ["我是谁", "五蕴与缝"], False, False, "待补 1")
cell(2, "修", "4 章", ["谁在观·观所", "观念·观灭"], emph=True)
cell(3, "证", "2 章", ["照见五蕴", "空亦复空"])
cell(3, "行", "1 章", ["度一切苦厄"])
cell(4, "行", "3 章", ["地藏之度", "「一切」之度·取字"])
cell(5, "行", "2 章", ["断舍离", "八正道"], False, False, "待补 2")
cell(5, "证", "0 章", ["—"], dashed=True, mark="待立")

f.t(100, 418, "横读是卷　纵读是四件事　空格不遮掩", 9, LG, 'start')

f.concl("十六格坐满，才是一部书；空格先标出来，才敢称体系")
print(f.save("docs/assets"))
