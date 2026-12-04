import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 三象：境·相·义
f=Fig("境·相·义","sanxiang")
rows=[("境","所对之物","花在枝上，不问你看不看",INK),
      ("相","呈于知者","色、形、香——识所变的那一份",OCH),
      ("义","所解之名","「这是玫瑰」——名言加上去",INK)]
y0=100; h=52; g=30
for i,(a,b,c,col) in enumerate(rows):
    y=y0+i*(h+g)
    f.rect(150,y,520,h,stroke=LINE,lw=.8)
    f.t(172,y+34,a,15,col,'start')
    f.line(206,y+10,206,y+h-10,color=LINE,lw=.8)
    f.t(226,y+22,b,11.5,INK,'start')
    f.t(226,y+40,c,10,LG,'start')
f.arr(112,y0+8,112,y0+2*(h+g)+h-4,color=OCH,lw=1.1)
f.t(100,y0+16,"加",9,LG,'end'); f.t(100,y0+2*(h+g)+h-6,"工",9,LG,'end')
f.t(150,y0+3*(h+g)-8,"每下一层，多一道手续；物未动，呈于你的已非一份。",11,BR,'start')
f.concl("所观不是物，是物呈于知的那一份")
f.save("docs/assets")

# 图二 三观三病
g2=Fig("三观三病","yao")
data=[("贪","不净观","见身实相，染无所附"),
      ("嗔","慈心观","见彼亦苦，怨无所立"),
      ("痴","因缘观","见法待缘，惑无所依")]
x0=100; w=180; gg=30
for i,(b,d,e) in enumerate(data):
    x=x0+i*(w+gg)
    g2.rect(x,110,w,58,stroke=LINE,lw=.8)
    g2.t(x+w/2,134,"病　"+b,12,INK)
    g2.t(x+w/2,156,"所治",9,LG)
    g2.arr(x+w/2,172,x+w/2,204,color=BR,lw=1)
    g2.rect(x,208,w,64,stroke=OCH,lw=.9)
    g2.t(x+w/2,234,d,12,OCH)
    g2.t(x+w/2,256,"所服",9,LG)
    g2.arr(x+w/2,276,x+w/2,306,color=BR,lw=1)
    g2.t(x+w/2,330,e,10,INK)
g2.t(380,366,"三观是药，各对一病；病去药亡，药不成为境。",11,BR)
g2.concl("药到病除，药亦不留")
g2.save("docs/assets")
print("ok")
