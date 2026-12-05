import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 三源一流
g=Fig("三源一流","duansheli")
g.t(60,106,"三个字，一条脉：远源在瑜伽经，近源在冲瑜伽，佛法是同根旁证。",10.5,BR,'start')

cols=[
 (52,"远源　印度瑜伽",["《瑜伽经》一·一二","修习·离欲，双柱","二·三〇 持戒含","不害·不盗·不贪"],LINE),
 (282,"近源　冲瑜伽",["冲正弘　一九二一—一九八五","一九七六年书已用「断捨離」","三行目：","断行·舍行·离行"],OCH),
 (512,"今用　整理术",["山下英子　二〇〇九年","断：不要的不进来","舍：多余的出去","离：不执于物"],LINE),
]
for x,h1,rows,st in cols:
    g.rect(x,124,196,152,stroke=st,lw=1.1)
    g.t(x+98,152,h1,11.5,INK)
    g.line(x+14,162,x+182,162,color=LINE,lw=.7)
    for i,r in enumerate(rows):
        g.t(x+98,182+i*23,r,8.8,BR)

# 箭头：一线贯通
for x0 in (252,482):
    g.arr(x0,200,x0+26,200,color=BR,lw=1.0)
g.t(265,192,"流",8.5,LG); g.t(495,192,"缩",8.5,LG)

# 佛教同根（虚线旁注）
g.rect(52,296,656,86,stroke=LINE,lw=.9,dash="4 4")
g.t(66,318,"同根旁注（非直承）：",9.5,OCH,'start')
g.t(66,340,"四正断　律仪断·断断·修断·防护断（《瑜伽师地论》卷二九）",9,LG,'start')
g.t(66,362,"舍心·舍受·舍念清净　｜　出离　nekkhamma（身离·心离）",9,LG,'start')

g.t(60,404,"同一字，三层深：瑜伽经讲「为什么舍」，冲瑜伽讲「怎么舍」，",9.5,BR,'start')
g.t(60,424,"整理术讲「今天舍哪一件」。越往下越能动手，越往上越能到底。",9.5,BR,'start')
g.concl("近源冲瑜伽，远源瑜伽经，佛法是同根")
g.save("docs/assets")

# 图二 反弹与递减
h=Fig("反弹与递减","fanfu")
h.t(90,116,"同一个人，两条曲线：一条来回，一条下去。",11,BR,'start')
h.line(110,392,660,392,color=BR,lw=1.0)
h.line(110,392,110,168,color=BR,lw=1.0)
h.t(96,166,"量",9,LG,'end'); h.t(664,404,"时",9,LG,'start')
pts=[(140,300),(200,220),(260,300),(320,220),(380,300),(440,220),(500,300)]
for i in range(len(pts)-1):
    h.line(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],color=LG,lw=1.0)
h.t(320,206,"买—扔：来回",9,LG)
dp=[(140,180),(220,206),(300,240),(380,272),(460,300),(540,322),(620,340)]
for i in range(len(dp)-1):
    h.line(dp[i][0],dp[i][1],dp[i+1][0],dp[i+1][1],color=OCH,lw=1.4)
h.t(560,306,"一次看清：下去",9,OCH)
h.t(90,424,"锯齿的每一次低点，都不是「少了」，是「又一轮」。",9,LG,'start')
h.concl("回弹者未离，落下者已舍")
h.save("docs/assets")
print("ok")
