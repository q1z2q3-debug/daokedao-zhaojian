import sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("一息两翼：吸与呼、交感与迷走、三脉", "sanmai")

def sine_path(x0, x1, cy, amp, cycles, steps=48, flip=False):
    pts = []
    for i in range(steps + 1):
        x = x0 + (x1 - x0) * i / steps
        y = cy + (-1 if flip else 1) * amp * math.sin(2 * math.pi * cycles * i / steps)
        pts.append((x, y))
    d = "M%.1f,%.1f" % pts[0] + "".join(" L%.1f,%.1f" % p for p in pts[1:])
    return d

# —— 左：一息曲线（吸升=交感偏，呼降=迷走偏）——
f.line(64, 268, 200, 268, LINE, 0.8)
f.path(sine_path(70, 196, 268, 34, 1), stroke=BR, fill="none", lw=1.6)
f.t(116, 242, "吸", 10, INK)
f.t(116, 228, "交感偏", 8.5, LG)
f.t(160, 314, "呼", 10, INK)
f.t(160, 328, "迷走偏", 8.5, OCH)
f.t(70, 352, "同一只把手，扳两套油门", 9, LG, 'start')

# —— 中：双螺旋与中脉 ——
def spiral(cx, y0, y1, amp, sign, steps=60):
    pts = []
    for i in range(steps + 1):
        y = y0 + (y1 - y0) * i / steps
        x = cx + sign * amp * math.sin(2 * math.pi * (i / steps) * 2)
        pts.append((x, y))
    return "M%.1f,%.1f" % pts[0] + "".join(" L%.1f,%.1f" % p for p in pts[1:])

f.path(spiral(315, 118, 300, 26, 1), stroke=BR, fill="none", lw=1.3)
f.path(spiral(315, 118, 300, 26, -1), stroke=LG, fill="none", lw=1.3)
f.line(315, 106, 315, 312, OCH, 1.2, "4,3")

f.t(250, 196, "ida 左·月·凉", 9, BR, 'end')
f.t(382, 196, "pingala 右·日·热", 9, BR, 'start')
f.t(315, 330, "sushumna 中·不偏", 9, OCH)
f.t(315, 344, "不是第三条路", 8.5, LG)

# —— 右：六行对照 ——
rows = [
    ("交感", "胸腰段 · 去甲肾上腺素 · 心率升"),
    ("副交感", "迷走 · 乙酰胆碱 · 心率降"),
    ("ida", "左 · 月 · 凉 · 偏静"),
    ("pingala", "右 · 日 · 热 · 偏动"),
    ("sushumna", "中 · 不偏 · 觉"),
    ("本书用", "呼长为先；鼻息作指示，不追中脉"),
]
y = 150
for i, (k, v) in enumerate(rows):
    f.t(470, y, k, 10.5, INK, 'start')
    f.t(540, y, v, 9, LG, 'start')
    if i < len(rows) - 1:
        f.line(468, y + 12, 712, y + 12, LINE, 0.8)
    y += 46

f.concl("呼是迷走的门，吸是交感的门；中脉不是第三条路，是不偏。")
f.save("scripts/fig")
print("ok")
