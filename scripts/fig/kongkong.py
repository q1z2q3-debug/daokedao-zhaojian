import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 空见三阶：药成病
g=Fig("空见三阶","kongjian")
g.t(90,112,"病、药、病：空本来是药，留住了就换一种病。",11,BR,'start')
g.t(90,132,"三阶不是三个见解，是同一个人可能走的三步。",9.5,LG,'start')
cols=[("一","见有","执实为病","见色见心，皆当实有",LINE,INK),
      ("二","修空","药到病除","照见五蕴皆空，取不再起",LINE,INK),
      ("三","住空","药留成病","空成境界、成身份、成退路",OCH,OCH)]
x0=74; w=196; gg=22
for i,(n,t1,l1,l2,st,col) in enumerate(cols):
    x=x0+i*(w+gg); y=186
    g.rect(x,y,w,104,stroke=st,lw=1.0)
    g.t(x+14,y+22,n,9.5,LG,'start')
    g.t(x+w/2,y+54,t1,15,col)
    g.t(x+w/2,y+78,l1,8.5,LG)
    g.t(x+w/2,y+94,l2,8,LG)
    if i<2: g.arr(x+w+2,y+52,x+w+gg-3,y+52,color=BR,lw=.9)
g.t(74,332,"此处最易错认：把第三步当成第一步的「更彻底版」。",9.5,LG,'start')
g.t(74,354,"其实第三步与第一步同病——都在「有所得」。",9.5,LG,'start')
g.concl("药到病除，药留病还")
g.save("docs/assets")

# 图二 三句
h=Fig("三句之空","sanju")
h.t(90,124,"同一句话走三遍：立、破、假名。",11,BR,'start')
h.t(90,146,"「佛说A，即非A，是名A」——把A换成「空」，即是空亦复空。",9.5,LG,'start')
rows=[("佛说空","为离诸见故：有见须破","破有",LINE,INK),
      ("即非空","空亦是见，见则须离","破空",OCH,OCH),
      ("是名空","二俱不立，假名安立","不堕断常",LINE,INK)]
for i,(a,b,c,st,col) in enumerate(rows):
    y=184+i*70
    h.rect(96,y,568,60,stroke=st,lw=.9)
    h.t(116,y+38,a,14,col,'start')
    h.t(268,y+37,b,10,BR,'start')
    h.t(590,y+38,c,9.5,LG,'start')
h.t(90,416,"三句不是三次否定，是一次看清：空不自空。",9.5,LG,'start')
h.concl("空不自空，方名为空")
h.save("docs/assets")
print("ok")
