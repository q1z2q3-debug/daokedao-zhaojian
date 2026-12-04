import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

# ── 图一：三退。四级台阶，末级无「我」
f = Fig("谁在观：四级退法", "tuisan")

rows = [
    ("身", "身体在知", "锚在鼻端、腹部——稳，也容易紧", 132, BR),
    ("心", "旁白在知", "一句「知息入」——细，也容易散", 192, BR),
    ("觉", "不锚而明", "亮而静——最像「本来面目」，也最像细我", 252, BR),
    ("观", "没有人，知在", "问不下去了，知没少一样", 312, OCH),
]
for ch, ans, note, y, col in rows:
    f.rect(64, y - 24, 44, 44, stroke=col, fill=P, lw=1.1)
    f.t(86, y + 4, ch, 19, col)
    f.t(130, y - 1, ans, 11, INK, 'start')
    f.t(130, y + 17, note, 8.4, LG, 'start')

for y in (162, 222, 282):
    f.line(86, y, 86, y + 24, LG, 0.8)
    f.t(114, y + 17, "再问：谁在知这个？", 7.6, LG, 'start')

f.t(64, 378, "退到底，退出来的不是「我」，是「知」。", 10, INK, 'start')
f.t(64, 402, "能不自能——如眼不能自见，刀不能自割。能的一头，永远抓不回来。", 8.6, LG, 'start')

f.concl("每退一层，问的人少一个，知没有少。")
f.save("scripts/fig")

# ── 图二：能所相待
g = Fig("能所相待：一有俱有，一无俱无", "nengsuo")

g.line(80, 150, 680, 150, INK, 1.4)
g.t(36, 138, "能观", 11, OCH, 'start')
g.t(680, 138, "知息入　知息出　知息长短", 8.6, LG)
g.gap(300, 150, 460, 150, half=10)
g.t(380, 144, "不自能", 8.6, OCH)

g.line(80, 300, 680, 300, INK, 1.4)
g.t(36, 288, "所观", 11, OCH, 'start')
g.t(680, 288, "息　身　受　心　法", 8.6, LG)
g.gap(300, 300, 460, 300, half=10)
g.t(380, 294, "不自立", 8.6, OCH)

# 相待之环：上下互指
g.path("M250,160 C250,210 250,240 250,290", stroke=LG, lw=1.0)
g.path("M250,282 L245,272 M250,282 L255,272", stroke=LG, lw=1.0)
g.path("M510,290 C510,240 510,210 510,160", stroke=LG, lw=1.0)
g.path("M510,168 L505,178 M510,168 L515,178", stroke=LG, lw=1.0)

g.t(380, 200, "一有俱有", 11, INK)
g.t(380, 224, "一无俱无", 11, INK)
g.t(380, 252, "相待而立，非各自有", 8.6, LG)

g.line(60, 344, 700, 344, LINE, 0.8)
g.t(40, 372, "说「能」时，「所」已在；说「所」时，「能」已在。二者同起同灭，不是两样东西碰在一起。", 9.2, INK, 'start')
g.t(40, 398, "故「观者」不是先有的一个谁，再去观；是「观」这件事一起，才有能所两分。", 9.2, INK, 'start')
g.t(40, 422, "把「能」当实体守住，即是守观者；把「所」当全部，即是失观者。两偏皆由此图可解。", 8.6, LG, 'start')

g.concl("能所相待：无能则所不立，无所则能不生。")
g.save("scripts/fig")
print("ok")
