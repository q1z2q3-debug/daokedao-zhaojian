import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

f = Fig("初禅五支：同时站着，不是排队走", "cap5")

branches = [
    ("寻", "vitakka", "把心放上去", "叩门", 70, BR),
    ("伺", "vicāra", "放上，擦着走", "抚摩", 195, BR),
    ("喜", "pīti", "身心踊跃", "如浪", 320, BR),
    ("乐", "sukha", "受上之适", "如水", 445, BR),
    ("一心", "ekaggatā", "不散，不二", "如镜", 570, OCH),
]
for name, sa, act, meta, x, col in branches:
    f.rect(x, 150, 110, 118, stroke=col, fill=P, lw=1.1)
    f.t(x + 55, 178, name, 15, col)
    f.t(x + 55, 196, sa, 8, LG)
    f.t(x + 55, 222, act, 9, INK)
    f.t(x + 55, 242, meta, 8.5, LG)

f.line(70, 288, 680, 288, BR, 1.0)
f.t(70, 308, "五支同时　·　缺一非初禅　·　不是五步", 10, INK, 'start')
f.t(70, 332, "二禅舍寻伺，名「无寻无伺」，内净一心：初禅与二禅的分界，就在「寻·伺」这两支。", 9, BR, 'start')
f.t(70, 358, "喜是动，乐是静；喜如浪，乐如水；一心不是「一个念头」，是「不二」。", 9, LG, 'start')
f.t(70, 382, "初禅又名「离生喜乐」：离五盖而生，不是离世界而得。", 9, OCH, 'start')

f.t(70, 408, "支外无支：所谓「入定」，不过就是这五样同时齐了；说要紧的第六样，那一定是「想」。", 9, BR, 'start')

f.concl("初禅之乐，不是得到了什么，是少了五盖的搅动。")
f.save("scripts/fig")
print("ok")
