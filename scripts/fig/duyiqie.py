import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 一切三义
g=Fig("「一切」三义","yiqie")
g.t(90,116,"「一切」不是一个数量，是三个方向上的不许省。",11,BR,'start')
cols=[("不拣","谁算","怨亲、善恶、信谤","一个都不剔",LINE,INK),
      ("无边","多少","众生界无尽","故不立「度完」",LINE,INK),
      ("不增不减","度了没有","实无众生得灭度","度而无所得",OCH,OCH)]
x0=74; w=196; gg=22
for i,(a,b,c,d,st,col) in enumerate(cols):
    x=x0+i*(w+gg); y=196
    g.rect(x,y,w,150,stroke=st,lw=1.0)
    g.t(x+w/2,y+40,a,14,col)
    g.t(x+w/2,y+72,"— "+b+" —",9,LG)
    g.t(x+w/2,y+102,c,8.5,LG)
    g.t(x+w/2,y+126,d,8.5,LG)
    if i<2: g.arr(x+w+2,y+75,x+w+gg-3,y+75,color=BR,lw=.9)
g.t(74,382,"三义合看：范围不剔、数量不立、结果不揽。",9.5,BR,'start')
g.t(74,404,"少一条，「一切」就缩成了「一些」。",9.5,LG,'start')
g.concl("少一义，一切即是一些")
g.save("docs/assets")

# 图二 暗不搬运
h=Fig("暗不搬运","anbu")
h.t(90,118,"度不是把苦搬走，是让光进来。",11,BR,'start')
h.rect(80,180,250,190,stroke=LINE,lw=1.0)
h.t(205,212,"室中有暗",11,INK)
for i in range(4):
    h.line(110+i*54,240,140+i*54,300,color=LG,lw=.6)
h.t(205,340,"暗不是东西，是「光未到」",9,LG)
h.arr(346,275,404,275,color=BR,lw=1.0)
h.t(375,258,"开窗",9,BR)
h.rect(420,180,250,190,stroke=OCH,lw=1.0)
h.t(545,212,"室明暗无",11,OCH)
for i in range(4):
    h.line(450+i*54,240,480+i*54,300,color=LG,lw=.6)
h.t(545,340,"暗无所去，而室已明",9,LG)
h.t(90,414,"问「暗去哪了」，问错了；该问「光进没进」。",9.5,LG,'start')
h.concl("无所度，而苦已度")
h.save("docs/assets")
print("ok")
