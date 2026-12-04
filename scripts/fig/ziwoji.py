import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("三个「我」：自、我、己", "ziwoji")

cols = [
    ("自", "鼻之象形", "这一口气", "色", "「鼻，引气自畀」", "息在则自在", 60, BR),
    ("我", "兵器之象形", "举起来划界", "行·识", "「我，施身自谓」", "说我在执取", 285, OCH),
    ("己", "绳之纠绕", "人我之间的自身", "受·想·行", "「己所不欲，勿施于人」", "在人中才成立", 510, BR),
]
for ch, form, what, yun, quote, judge, x, col in cols:
    f.rect(x, 104, 190, 196, stroke=col, fill=P, lw=1.1)
    f.t(x + 95, 152, ch, 32, col)
    f.t(x + 95, 172, form, 8.4, LG)
    f.line(x + 40, 184, x + 150, 184, LINE, 0.8)
    f.t(x + 95, 206, what, 10, INK)
    f.t(x + 95, 228, "当蕴　" + yun, 9, col)
    f.t(x + 95, 258, quote, 7.6, LG)
    f.t(x + 95, 280, judge, 8.4, INK)

f.t(60, 330, "字形示意，非摹本　·　三字不同源、不同形，各把住「我」的一层", 8.6, LG, 'start')

f.line(60, 356, 700, 356, LINE, 0.8)
f.t(60, 380, "鼻会塞，兵器会放，绳结会解——三样都不是一个可以指认的实体。", 10, INK, 'start')
f.t(60, 408, "回到第二章那只杯：色是杯底（自），受想行是杯壁（己），识是把杯认作「我的」那一念（我）。", 8.8, LG, 'start')

f.concl("色是自，执是我，关系是己。")
f.save("scripts/fig")
print("ok")
