import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 八支归三学
g=Fig("八支归三学","bazhengdao")
g.t(60,106,"戒、定、慧三学，八支归位；正见不在队首排队，它在最前面看路。",10.5,BR,'start')

bands=[(130,"慧",[(166,"正见",True,150),(330,"正志",False,150)]),
       (214,"戒",[(166,"正语",False,130),(310,"正业",False,130),(454,"正命",False,130)]),
       (298,"定",[(166,"正精进",False,150),(330,"正念",False,150),(494,"正定",False,150)])]
for y,lab,items in bands:
    g.rect(150,y,550,66,stroke=LINE,lw=.9)
    g.t(112,y+38,lab,15,INK)
    for x,name,och,w in items:
        g.rect(x,y+14,w,38,stroke=OCH if och else LINE,lw=1.1 if och else .8)
        g.t(x+w/2,y+39,name,11.5,OCH if och else INK)

for y0 in (196,280):
    g.arr(690,y0,690,y0+16,color=BR,lw=1.0)
g.t(676,206,"生",8.5,LG,'end'); g.t(676,290,"生",8.5,LG,'end')

g.t(60,386,"修时相生：正见生正志，乃至正念生正定（《中阿含·圣道经》）。",9.5,BR,'start')
g.t(60,408,"证时一时：八支在一念中俱起——故不可只修一支，废其余七。",9.5,BR,'start')
g.t(60,430,"「若见邪见是邪见者，是谓正见」：认得自己的错，才算入门。",9.5,LG,'start')
g.concl("正见是眼，七支是脚")
g.save("docs/assets")

# 图二 一日三次
h=Fig("一日三次","yiri")
h.t(60,106,"八支排不进日程，只能排进三次回头：晨定标，日守闸，夜回一支。",10.5,BR,'start')
h.line(90,262,680,262,color=BR,lw=1.0)
h.line(90,262,680,262,color=OCH,lw=2.2,dash="6 5")
h.t(676,250,"正精进贯穿",8.5,OCH,'end')

cols=[(120,"晨","标尺",["正见一句","正志一句"],["遇事：没有一件专为我","今日：少伤一个人"]),
      (330,"日","三闸",["正语·正业·正命"],["真的吗·必要吗·慈吗","有没有骗·能否当众说清"]),
      (540,"夜","回一支",["正念 或 正定","十分钟"],["跑了，回来","念与精进，同时练到"])]
for x,when,title,big,notes in cols:
    h.rect(x,132,140,96,stroke=LINE,lw=.9)
    h.t(x+70,152,when,12,INK)
    h.t(x+70,172,title,10,OCH)
    h.t(x+70,196,big[0],9,LG)
    if len(big)>1: h.t(x+70,212,big[1],9,LG)
    h.dot(x+70,262,3.2,OCH)
    for i,n in enumerate(notes):
        h.t(x+70,292+i*20,n,8.5,BR)

h.t(60,348,"日间三闸最容易被跳过：因为它不占时间，只占一句真话。",9.5,LG,'start')
h.t(60,392,"晨的两句不是口号，是给一天定标尺；夜要用它量。",9.5,BR,'start')
h.t(60,414,"语出前三问，事动手前问一句「这一件里有没有骗」。",9.5,LG,'start')
h.concl("八支不在座上，在三次回头里")
h.save("docs/assets")
print("ok")
