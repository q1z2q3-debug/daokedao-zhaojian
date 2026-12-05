import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 自渡与他度
g=Fig("自渡与他度","zidu")
g.t(90,116,"两件事各管一段，谁也不替谁。",11,BR,'start')
g.line(380,150,380,420,color=LINE,lw=.8,dash="4 4")
g.t(190,168,"自 渡",13,INK)
g.t(570,168,"他 度",13,INK)
left=["业必自受：无人能代","道必自行：无人能替","觉必自证：说食不饱"]
right=["缘不可无：无师无法无僧","灯不可少：暗处须有人点","愿不可断：无人发起则无人行"]
for i,a in enumerate(left):
    y=210+i*60
    g.t(100,y,"· "+a,9.5,BR,'start')
for i,a in enumerate(right):
    y=210+i*60
    g.t(410,y,"· "+a,9.5,BR,'start')
g.t(100,404,"说到「不能代」为止",9,LG,'start')
g.t(410,404,"说到「不能无」为止",9,LG,'start')
g.concl("他不能替你走，能在你走不动处点灯")
g.save("docs/assets")

# 图二 地藏之度四相
h=Fig("地藏之度","disi")
h.t(90,120,"愿的四个方向：向下、不设条件、就地、长程。",11,BR,'start')
rows=[("一","向下","不向高处去","地狱最深处即道场",LINE,INK),
      ("二","不设条件","不待你清净","先度最不堪者",OCH,OCH),
      ("三","就地","不在苦外度","苦处即是度处",LINE,INK),
      ("四","长程","不以一生计","累劫重誓",LINE,INK)]
for i,(n,a,b,c,st,col) in enumerate(rows):
    y=166+i*62
    h.rect(96,y,540,52,stroke=st,lw=1.0)
    h.t(114,y+32,n,9,LG,'start')
    h.t(148,y+32,a,12.5,col,'start')
    h.t(262,y+31,b,9.5,BR,'start')
    h.t(420,y+31,c,9,LG,'start')
h.t(96,428,"四相合看，是一句话：度不挑对象，也不挑时候。",9,LG,'start')
h.concl("愿不是等数字归零，是不设条件")
h.save("docs/assets")
print("ok")
