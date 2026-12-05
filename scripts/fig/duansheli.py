import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 三字与三关
g=Fig("本义与借义","duansheli")
g.t(90,112,"三个行目，两重读法：上为本义，下为今用。",11,BR,'start')
cols=[("断","断恶修善","四正勤之首","断不需要的进来",LINE,INK),
      ("舍","舍着施与","舍心·布施","舍多余的出去",LINE,INK),
      ("离","出离执取","身离·心离","不把「少」当成就",OCH,OCH)]
for i,(a,b,c,d,st,col) in enumerate(cols):
    x=74+i*212; y=160
    g.rect(x,y,190,132,stroke=st,lw=1.0)
    g.t(x+95,y+36,a,16,col)
    g.t(x+95,y+62,b,9.5,BR)
    g.t(x+95,y+82,c,8.5,LG)
    g.line(x+14,y+96,x+176,y+96,color=LINE,lw=.7,dash="3 3")
    g.t(x+95,y+116,d,8.5,LG)
g.t(74,326,"上为重，下为轻；今用不是错，是同一动作缩到了一间屋子。",9.5,BR,'start')
g.t(74,348,"故评价它，不判其浅，先认其源。",9.5,LG,'start')
g.t(74,392,"一个字丢了一半，就会把「扔」当成「断」。",9.5,LG,'start')
g.concl("源正，流缩，可回")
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
