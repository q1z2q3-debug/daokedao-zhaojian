import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("三家三刀：名、蕴、器", "sanjia")

cols = [
    ("道", "老子·一章", "「道可道，非常道；", "名可名，非常名」", "说得出名的我", "不是那个我", "名", 60, BR),
    ("佛", "《心经》", "「照见五蕴皆空，", "度一切苦厄」", "一名之内", "拆作五样假合", "蕴", 285, BR),
    ("儒", "《论语·为政》", "「君子不器」", "", "别把自己铸成", "只有一种用处", "器", 510, BR),
]
for ch, src, q1, q2, l1, l2, knife, x, col in cols:
    f.rect(x, 96, 190, 214, stroke=col, fill=P, lw=1.1)
    f.t(x + 95, 140, ch, 26, INK)
    f.t(x + 95, 158, src, 8, LG)
    f.line(x + 34, 168, x + 156, 168, LINE, 0.8)
    f.t(x + 95, 188, q1, 8.8, INK)
    if q2:
        f.t(x + 95, 202, q2, 8.8, INK)
    f.t(x + 95, 232, l1, 9, INK)
    f.t(x + 95, 248, l2, 9, INK)
    f.t(x + 95, 288, "刀·" + knife, 11, OCH)

f.t(60, 340, "横看三家：一横切、一竖拆、一轻放——刀口都朝「实体化的我」", 9.2, LG, 'start')

f.line(60, 358, 700, 358, LINE, 0.8)

f.t(60, 384, "民间两句，方向相反：", 9.6, INK, 'start')
f.t(60, 404, "「昨日种种，皆成今我」——积。（原作「譬如昨日死」，被改成「皆成今我」）", 8.8, LG, 'start')
f.t(60, 424, "「你就是当下的你」——断。（近禅门「当下」，与「三心不可得」同路）", 8.8, LG, 'start')

f.concl("三家都不给答案，只递刀：道破名，佛拆蕴，儒破器。")
f.save("scripts/fig")
print("ok")
