import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("两套油门：自主神经详图", "zizhu")

# —— 起源两栏 ——
f.t(70, 100, "副交感", 11.5, INK, 'start')
f.t(70, 116, "颅（迷走 Ⅹ 等）＋ 骶（S2–S4）", 9, LG, 'start')
f.t(70, 132, "节前 ACh → 节后 ACh", 9, BR, 'start')
f.line(376, 92, 376, 138, LINE, 0.9)
f.t(392, 100, "交感", 11.5, INK, 'start')
f.t(392, 116, "胸腰（T1–L2 侧角）", 9, LG, 'start')
f.t(392, 132, "节前 ACh → 节后 NE（汗腺 ACh）", 9, BR, 'start')

# —— 效应表 ——
f.line(60, 160, 700, 160, BR, 1.0)
f.t(90, 176, "器官", 9.5, LG, 'start')
f.t(300, 176, "交感　应战", 9.5, LG, 'start')
f.t(520, 176, "副交感　修养", 9.5, LG, 'start')
f.line(60, 184, 700, 184, LINE, 0.8)

rows = [
    ("心", "心率升、收缩力增", "心率降、休息"),
    ("支气管", "扩张、通气增", "收缩、分泌增"),
    ("消化道", "蠕动抑、分泌减", "蠕动起、分泌增"),
    ("瞳孔", "放大", "缩小"),
    ("血管", "皮肤内脏收缩、肌肉扩张", "多数扩张、血流缓"),
    ("汗腺／肾上腺", "汗出、髓质释肾上腺素", "—"),
]
y = 206
for i, (org, sym, par) in enumerate(rows):
    f.t(90, y, org, 10, INK, 'start')
    f.t(300, y, sym, 9, BR, 'start')
    f.t(520, y, par, 9, BR, 'start')
    if i < len(rows) - 1:
        f.line(60, y + 9, 700, y + 9, LINE, 0.6)
    y += 26

# —— 呼吸接口 ——
f.line(60, 360, 700, 360, BR, 1.0)
f.t(70, 378, "三处接口", 9, LG, 'start')
f.t(148, 378, "迷走是唯一穿过膈肌上下的神经", 9.5, INK, 'start')
f.t(148, 396, "肺牵张感受器：吸气报信，呼气收信", 9.5, INK, 'start')
f.t(148, 414, "RSA：吸时心率略快，呼时略慢——呼吸是外接的那只手", 9.5, OCH, 'start')

f.concl("一套应战，一套修养；呼吸是唯一能同时扳动两套的手。")
f.save("scripts/fig")
print("ok")
