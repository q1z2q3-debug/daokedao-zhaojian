import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 三字与三关
g=Fig("断·舍·离","duansheli")
g.t(90,112,"三个字管三个门：进、出、执。",11,BR,'start')
cols=[("断","入口","不需要的不进来","舍境",LINE,INK),
      ("舍","出口","多余的流出去","舍人",LINE,INK),
      ("离","执处","不把「少」当成就","舍见",OCH,OCH)]
for i,(a,b,c,d,st,col) in enumerate(cols):
    x=74+i*212; y=170
    g.rect(x,y,190,112,stroke=st,lw=1.0)
    g.t(x+95,y+34,a,16,col)
    g.t(x+95,y+58,b,9,LG)
    g.t(x+95,y+80,c,8.5,LG)
    g.t(x+95,y+100,d,8.5,(OCH if i==2 else BR))
g.t(74,318,"断与舍，都是「事」；离，才是「我的」。",9.5,BR,'start')
g.t(74,340,"前两字今日可做，第三字做不了假。",9.5,LG,'start')
g.line(74,366,610,366,color=LINE,lw=.8,dash="4 4")
g.t(74,392,"故曰：断舍离三字，两字在门口，一字在门上。",9.5,LG,'start')
g.concl("减物易，减「我的」难")
g.save("docs/assets")

# 图二 反弹与递减
h=Fig("反弹与递减","fanfu")
h.t(90,116,"同一个人，两条曲线：一条来回，一条下去。",11,BR,'start')
h.line(110,392,660,392,color=BR,lw=1.0)
h.line(110,392,110,168,color=BR,lw=1.0)
h.t(96,166,"量",9,LG,'end'); h.t(664,404,"时",9,LG,'start')
# 锯齿：买—扔循环
pts=[(140,300),(200,220),(260,300),(320,220),(380,300),(440,220),(500,300)]
for i in range(len(pts)-1):
    h.line(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],color=LG,lw=1.0)
h.t(320,206,"买—扔：来回",9,LG)
# 递减
dp=[(140,180),(220,206),(300,240),(380,272),(460,300),(540,322),(620,340)]
for i in range(len(dp)-1):
    h.line(dp[i][0],dp[i][1],dp[i+1][0],dp[i+1][1],color=OCH,lw=1.4)
h.t(560,306,"一次看清：下去",9,OCH)
h.t(90,424,"锯齿的每一次低点，都不是「少了」，是「又一轮」。",9,LG,'start')
h.concl("回弹者未离，落下者已舍")
h.save("docs/assets")
print("ok")
