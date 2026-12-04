import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("三层空：杯内、器外、空亦复空", "sankong")

# —— 左：器界虚线框与杯剖面 ——
f.rect(120, 112, 240, 218, stroke=LG, fill="none", lw=0.9, dash="3,3")   # 器界
# 外壁上口 / 内壁 / 底
f.path("M150,158 L195,300 L285,300 L330,158", stroke=BR, fill="none", lw=1.2)
f.path("M160,168 L203,292 L277,292 L320,168", stroke=BR, fill="none", lw=1.0)
f.rect(196, 293, 88, 7, stroke=BR, fill=BR, lw=0.8)   # 色：底，褐色带
f.line(203, 292, 277, 292, BR, 1.0)
# 口沿
f.path("M150,158 Q240,148 330,158", stroke=BR, fill="none", lw=0.9, dash="2,2")
# 器内之空（淡填）
f.path("M160,168 L203,292 L277,292 L320,168 Q240,158 160,168", stroke="none", fill="#EFE7D8", lw=0)

# ① 器内之空
f.dot(238, 196, 2.2, OCH)
f.t(238, 212, "① 器内之空", 10, OCH)
f.t(238, 228, "依器而立", 8.5, LG)
# ② 器外之空
f.dot(300, 130, 2.2, BR)
f.t(300, 146, "② 器外之空", 9.5, INK)
# ③ 太极（框外）
f.ring(415, 205, 15, OCH, 1.1)
f.ring(415, 205, 6, OCH, 0.9)
f.t(415, 205 + 3.5, "空", 7.5, OCH)
f.t(415, 236, "③ 空亦复空", 9.5, OCH)
f.t(415, 250, "不依一物", 8.5, LG)

# —— 右：三层表 ——
f.t(486, 104, "三层，一处比一处不肯停", 11, INK, 'start')
rows = [
    ("① 器内之空", "杯口之内，依器而立", "破「有」"),
    ("② 器外之空", "器界既撤，无内无外", "破「空」"),
    ("③ 空亦复空", "不依一物，连空亦不立", "破「我在破」"),
]
y = 132
for i, (name, note, brk) in enumerate(rows):
    f.t(486, y + 14, name, 11, INK, 'start')
    f.t(486, y + 30, note, 9, LG, 'start')
    f.t(706, y + 14, brk, 9, BR, 'end')
    if i < 2:
        f.line(480, y + 44, 710, y + 44, LINE, 0.8)
    y += 56

# —— 下：三态轴 ——
f.line(110, 372, 690, 372, LINE, 0.9)
for x, lb in [(180, "执有"), (400, "执空"), (620, "空空")]:
    f.ring(x, 372, 3.6, BR, 1.0)
    f.t(x, 358, lb, 10, INK)
f.t(180, 394, "见杯，不见空", 8.5, LG)
f.t(400, 394, "见空，失其用", 8.5, LG)
f.t(620, 394, "空有不守，假名而用", 8.5, LG)

f.concl("破五蕴，破空，破空空——三破不是三层楼，是三次撤手。")
out = "scripts/fig/sankong.svg"
f.save("scripts/fig")
print(open(out, encoding="utf-8").read().count("<text"), "text nodes")
