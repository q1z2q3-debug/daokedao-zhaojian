import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 三系共通骨架
g=Fig("三系一骨","gujia")
g.t(90,112,"三系各说各的，骨架只有一副。",11,BR,'start')
sysrows=[("南传","四谛·十六行相","收于解脱",96),
         ("汉传","三苦·中道","收于菩提",300),
         ("藏传","三苦六苦·道次第","收于菩提心",504)]
for n,a,b,x in sysrows:
    g.rect(x,150,158,86,stroke=LINE,lw=.9)
    g.t(x+79,178,n,13,INK)
    g.t(x+79,200,a,8.5,LG)
    g.t(x+79,218,b,8.5,LG)
    g.line(x+79,238,x+79,268,color=LINE,lw=.8)
g.t(380,290,"同 一 副 骨",9,LG)
chain=[("苦","如实见"),("集","取与爱"),("灭","苦有尽"),("道","戒定慧")]
for i,(a,b) in enumerate(chain):
    x=74+i*160; y=316
    g.rect(x,y,130,70,stroke=(OCH if i==1 else LINE),lw=1.0)
    g.t(x+65,y+32,a,15,(OCH if i==1 else INK))
    g.t(x+65,y+54,b,9,LG)
    if i<3: g.arr(x+131,y+35,x+157,y+35,color=BR,lw=.9)
g.t(90,414,"差别不在骨架，在「为谁而度」这一句收口。",9.5,LG,'start')
g.concl("三系异口，同说一苦")
g.save("docs/assets")

# 图二 三苦与取
h=Fig("三苦与取","sanku")
h.t(90,116,"苦有三层，一层比一层细，一层比一层难见。",11,BR,'start')
rows=[("苦苦","苦上加苦","病、老、别离","苦受",LINE,INK),
      ("坏苦","乐坏成苦","聚散、盛衰","乐受",LINE,INK),
      ("行苦","念念不停","不必有坏事","舍受",OCH,OCH)]
for i,(a,b,c,d,st,col) in enumerate(rows):
    y=160+i*76
    h.rect(96,y,470,62,stroke=st,lw=1.0)
    h.t(120,y+38,a,14,col,'start')
    h.t(210,y+37,b,10.5,BR,'start')
    h.t(340,y+37,c,9.5,LG,'start')
    h.t(500,y+37,d,9.5,LG,'start')
h.rect(96,392,470,34,stroke=LINE,lw=.9)
h.t(120,414,"取：把三者当成「我的」",11,OCH,'start')
h.t(586,244,"↑ 越往下",9,LG,'start')
h.t(586,262,"越细、越难见、越根本",8.5,LG,'start')
h.concl("苦不在受，在取")
h.save("docs/assets")
print("ok")
