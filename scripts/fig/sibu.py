import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("怕来时的四步：一步不许跳", "sibu")

steps = [
    (80, 110, "① 不动念", "不分析「为什么怕」", "一问，就把怕续上", OCH),
    (185, 172, "② 只长呼", "吸 4 秒 · 呼 6 秒", "身未落地，莫观心", BR),
    (290, 234, "③ 观身受", "胸紧 · 手凉 · 息短", "看一处，松一处", BR),
    (395, 296, "④ 看它散", "不接话，它自走完", "散了，不挽留", OCH),
]

for x, y, name, act, note, col in steps:
    f.rect(x, y, 140, 54, stroke=col, fill=P, lw=1.1)
    f.t(x + 10, y + 20, name, 11, col, 'start')
    f.t(x + 10, y + 36, act, 8.5, INK, 'start')
    f.t(x + 10, y + 48, note, 8, LG, 'start')

for i in range(3):
    x0 = steps[i][0] + 140 - 8
    y0 = steps[i][1] + 54
    x1 = steps[i + 1][0] + 8
    y1 = steps[i + 1][1] - 6
    f.arr(x0, y0, x1, y1, BR, 0.9)

f.rect(552, 160, 162, 152, stroke=LINE, fill=P, lw=0.8, dash="2,3")
f.t(564, 182, "四步不许跳", 10, INK, 'start')
f.t(564, 200, "跳了第一步，", 9, LG, 'start')
f.t(564, 216, "后三步全成对抗：", 9, LG, 'start')
f.t(564, 232, "长呼成了压，", 9, LG, 'start')
f.t(564, 248, "观受成了忍，", 9, LG, 'start')
f.t(564, 264, "看散成了赶。", 9, LG, 'start')

f.t(80, 400, "由念入息，由息入受，由受见散——一步比一步靠身，一步比一步少话。", 9, LG, 'start')

f.concl("四步一步不许跳；跳了第一步，后三步全成对抗。")
f.save("scripts/fig")
print("ok")
