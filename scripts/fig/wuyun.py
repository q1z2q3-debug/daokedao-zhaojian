import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

f=Fig("五蕴与五执","wuyun")
rows=[("色","变碍为义：四大与所造","执身为我","身非我"),
      ("受","领纳为义：苦、乐、舍","执受为我","受非我"),
      ("想","取像为义：取相立名","执见为我","见非我"),
      ("行","造作为义：迁流造作","执所为为我","行非我"),
      ("识","了别为义：分别境相","执心为我","心非我")]
y0=96; h=48; g=18
for i,(a,b,c,d) in enumerate(rows):
    y=y0+i*(h+g)
    f.rect(96,y,560,h,stroke=LINE,lw=.8)
    f.t(120,y+31,a,15,OCH,'start')
    f.line(150,y+8,150,y+h-8,color=LINE,lw=.8)
    f.t(168,y+21,b,10.5,INK,'start')
    f.t(168,y+39,c,9.5,LG,'start')
    f.t(604,y+31,d,10.5,BR,'start')
f.t(96,y0+5*(h+g)-4,"五处一一推求，皆无「我」可得；非破蕴，是破执。",11,BR,'start')
f.concl("五蕴皆空：不是蕴没有了，是我没有了")
f.save("docs/assets")

g2=Fig("空之三读","kong")
steps=[("一","空非无","破常见：先不许","把世界说没",LINE,INK),
       ("二","无自性","正说：缘起故","无自性故空",OCH,OCH),
       ("三","空亦空","破空见：若复","见于空，则不化",LINE,INK)]
x0=90; w=186; gg=26
for i,(n,t1,l1,l2,st,col) in enumerate(steps):
    x=x0+i*(w+gg); y=300-i*54
    g2.rect(x,y,w,104,stroke=st,lw=1.0)
    g2.t(x+14,y+22,n,9.5,LG,'start')
    g2.t(x+w/2,y+52,t1,15,col)
    g2.t(x+w/2,y+76,l1,8.5,LG)
    g2.t(x+w/2,y+92,l2,8.5,LG)
    if i<2: g2.arr(x+w+3,y+52,x+w+gg-4,y+52-54,color=BR,lw=.9)
g2.t(90,150,"三读不是三个答案，是同一句话的三道关。",11,BR,'start')
g2.t(90,196,"进得去，出得来；出不来，空就成了新的所。",9.5,LG,'start')
g2.concl("空是药，不是家")
g2.save("docs/assets")
print("ok")
