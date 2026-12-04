import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("十六事是刻度，六门是步法", "cap16")

groups = [
    ("身念处", "知息长 · 知息短 · 觉知全身 · 安息身行", 108),
    ("受念处", "觉喜 · 觉乐 · 觉心行 · 安息心行", 150),
    ("心念处", "觉心 · 令心喜 · 令心定 · 令心解脱", 192),
    ("法念处", "观无常 · 观离 · 观灭 · 观舍", 234),
]
for name, items, y in groups:
    f.rect(80, y, 610, 34, stroke=BR, fill=P, lw=0.9)
    f.t(92, y + 22, name, 10.5, INK, 'start')
    f.t(188, y + 21, items, 9.5, BR, 'start')

# 六门
doors = [("数", 90, BR), ("随", 192, BR), ("止", 294, OCH), ("观", 396, BR), ("还", 498, BR), ("净", 600, BR)]
for name, x, col in doors:
    f.rect(x, 330, 88, 32, stroke=col, fill=P, lw=1.1)
    f.t(x + 44, 351, name, 12, col)

f.t(80, 292, "数 · 随　≈　身念处：知息长短、觉知全身、安息身行", 9, BR, 'start')
f.t(80, 310, "止　≈　受、心念处（定）　　　观 · 还 · 净　≈　法念处：无常 · 离 · 灭 · 舍", 9, BR, 'start')

f.t(80, 390, "本书按：两尺大致相对，不必逐格对齐——刻度量深浅，步法管走路。", 9, LG, 'start')

f.concl("十六事量你走到多深，六门告诉你下一步迈哪只脚。")
f.save("scripts/fig")
print("ok")
