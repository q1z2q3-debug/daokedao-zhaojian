import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("四量图：宽 · 密 · 容 · 稳", "siliang")

# —— 左：宽－密 平面
ox, oy = 118, 384          # 原点
x1, y1 = 424, 118          # 轴端
f.line(ox, oy, x1, oy, color=INK, lw=1)      # 横轴（宽）
f.line(ox, oy, ox, y1, color=INK, lw=1)      # 纵轴（密）
f.t(x1, oy + 18, "宽 W　一息 3s → 8s", size=10, color=INK, anchor="end")
f.t(ox - 10, y1 + 4, "密 D", size=10, color=INK, anchor="end")

f.t(ox + 6, y1 - 14, "分辨率×保真×吞吐", size=9, color=LG, anchor="start")

# 中位线
mx, my = 268, 252
f.line(mx, y1, mx, oy, color=LINE, lw=1, dash="4 4")
f.line(ox, my, x1, my, color=LINE, lw=1, dash="4 4")

# 四象限字
f.t(352, 344, "散", size=11, color=BR)
f.t(180, 150, "窄", size=11, color=BR)

# 同抬线（唯一强调）
f.line(ox + 6, oy - 6, x1 - 10, y1 + 10, color=OCH, lw=1.4, dash="1 0")

# 三点
f.dot(360, 322, 3.2, color=BR)
f.t(366, 306, "宽而稀", size=9, color=BR, anchor="start")
f.dot(222, 200, 3.2, color=BR)
f.t(244, 170, "密而狭", size=9, color=BR, anchor="start")
f.dot(352, 196, 3.2, color=OCH)
f.t(300, 106, "同抬线——宽与密同比升", size=9, color=OCH)

# —— 右：四量四牌
bx, bw = 470, 226
rows = [
    ("宽 W", "一息之长短，3–8 秒可调", "验：数息十数不乱"),
    ("密 D", "分辨·保真·吞吐，三者互制", "验：三息之后还余几层"),
    ("容 C = W×D", "当念所能容纳并保持之层数", "验：一念能持几层不失"),
    ("稳 T", "三十日内 D 之波动，愈小愈稳", "验：σ，不看一日之高"),
]
top, gap = 118, 74
for i, (name, desc, proof) in enumerate(rows):
    y = top + i * gap
    f.rect(bx, y, bw, 62, stroke=LINE, fill=None, lw=1)
    f.t(bx + 12, y + 20, name, size=11, color=INK, anchor="start")
    f.t(bx + 12, y + 38, desc, size=9.5, color=BR, anchor="start")
    f.t(bx + 12, y + 54, proof, size=9, color=LG, anchor="start")

# —— 底部居中小注（结论之上）

f.concl("宽而不密则散，密而不宽则窄；容而不稳是偶得，稳而不容是守拙。")
f.save("scripts/fig")
print("saved")
