import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("一息穿三层：脑干造节律、边缘定色彩、皮层给指令", "sancengnao")

bands = [
    (104, "思维脑", "新皮层", "运动皮层 · 前额叶 · 注意网络", "给指令与注意　能改"),
    (168, "情绪脑", "边缘系", "杏仁核 · 岛叶 · 下丘脑", "定色彩　有受"),
    (232, "爬行脑", "脑　干", "pre-Bötzinger · 孤束核 · 疑核", "造节律　自动"),
]

for y, name, sub, parts, fn in bands:
    f.rect(70, y, 262, 44, stroke=BR, fill=P, lw=1.0)
    f.t(80, y + 18, name, 11.5, INK, 'start')
    f.t(80, y + 34, sub, 8.5, LG, 'start')
    f.t(148, y + 22, parts, 9, BR, 'start')
    f.line(332, y + 22, 458, y + 22, LINE, 0.9)
    f.line(332, y + 22, 340, y + 22, LG, 0.8)
    f.t(468, y + 26, fn, 10, INK, 'start')

# 带间的网：短竖虚线，示意相连而非叠放
for x in (196, 236):
    f.line(x, 148, x, 168, LG, 0.8, "2,2")
    f.line(x, 212, x, 232, LG, 0.8, "2,2")

# 一息穿三层（赭）
f.line(340, 96, 340, 292, OCH, 1.4)
f.path("M336,292 L340,300 L344,292", stroke=OCH, fill=OCH, lw=0)
f.t(340, 314, "一息穿三层", 9, OCH)

# 三条通路
f.t(70, 340, "三条通路", 9, LG, 'start')
f.t(70, 358, "皮层 → 延髓 → 膈肌：随意改", 9.5, INK, 'start')
f.t(70, 376, "延髓 → 迷走 → 心：自主降", 9.5, INK, 'start')
f.t(70, 394, "脑干 → 岛叶 → 皮层：内感受", 9.5, INK, 'start')

# 右下：更正
f.t(470, 356, "三重脑是隐喻，", 9, LG, 'start')
f.t(470, 372, "不是解剖分层；", 9, LG, 'start')
f.t(470, 388, "三层在一张网里。", 9, LG, 'start')

f.concl("三层不是三台发动机，是一张网；一息穿过三层。")
f.save("scripts/fig")
print("ok")
