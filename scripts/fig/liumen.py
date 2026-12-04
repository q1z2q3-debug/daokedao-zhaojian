import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG
f=Fig("六门：数随止观还净","liumen")
men=[("数","息之数","治散"),("随","息之出入","治浮"),("止","心之一处","治动"),
     ("观","所观之相","治暗"),("还","能观之心","治著"),("净","二俱不立","治净执")]
x0=52; w=104; g=6; base=330
for i,(a,b,c) in enumerate(men):
    x=x0+i*(w+g); y=base-i*40
    f.rect(x,y,w,58,stroke=LINE,lw=.9)
    f.t(x+w/2,y+23,a,14,INK)
    f.t(x+w/2,y+39,b,8.5,LG)
    f.t(x+w/2,y+52,c,9,BR)
    if i: f.arr(x-6,y+26,x-6+6+0,y+26,color=BR,lw=.8)
# 上行箭与退行
f.arr(x0+8,base+72,x0+8,base+58,color=BR,lw=.8)
f.t(x0+2,base+88,"起",9,LG,'end')
f.t(96,104,"此门只为调心，不为计级；失则退，退不是败。",11,BR,'start')
f.arr(700,150,700,318,color=OCH,lw=1.0)
f.t(690,240,"退",10,OCH,'end')
f.concl("六门是路，不是阶；退回来，仍是这条路")
f.save("docs/assets")
print("ok")
