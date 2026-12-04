import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 一念四相：观照在上
f=Fig("一念四相","niannian")
f.line(110,300,650,300,color=INK,lw=1)
f.path("M110,300 C150,300 170,196 235,196 L360,196 C425,196 445,300 500,300 L650,300",stroke=INK,lw=1.4,fill="none")
segs=[(110,235,"生"),(235,360,"住"),(360,500,"异"),(500,650,"灭")]
for a,b,n in segs:
    f.t((a+b)/2,330,n,12,INK)
    if a!=110: f.line(a,296,a,306,color=LINE,lw=.8)
f.t(110,352,"起",9,LG,'start'); f.t(650,352,"落",9,LG,'end')
f.line(110,178,650,178,color=OCH,lw=1.0)
f.t(128,166,"观：照其全相，不居其中",10.5,OCH,'start')
f.t(262,120,"念不能自存：有起必有落，有住必有异。",11,BR,'start')
f.concl("观不随念，念不待观")
f.save("docs/assets")

# 图二 二无常
g=Fig("二无常","wuchang")
g.path("M150,254 C150,150 300,112 380,112 C460,112 610,150 610,254 C610,358 460,396 380,396 C300,396 150,358 150,254",stroke=INK,lw=1.2,fill="none")
g.t(380,172,"相续无常：一期生灭",11,INK)
g.t(380,196,"（人身、世事、聚散）",9,LG)
for i in range(11):
    x=225+i*31
    g.dot(x,300,2.2,INK)
g.line(215,300,585,300,color=LINE,lw=.8)
g.t(380,330,"刹那无常：念念迁流",10.5,OCH)
g.t(380,352,"（一弹指六十刹那，一刹那九百生灭——旧说，取意）",8.5,LG)
g.t(150,84,"粗看一期，细看一念；两层不是两物，是一物的两面。",11,BR,'start')
g.concl("无常不在远处，在念头的接缝里")
g.save("docs/assets")
print("ok")
