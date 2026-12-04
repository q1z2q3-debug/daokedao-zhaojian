import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG
f=Fig("四术落层","sishu")
rows=[("识","元认知","监测与调整两分","其险：合成一个我，落回脑内小人"),
      ("想","观　想","按根门分类，证分类的是所观","其险：造出「想象的观者」，最像细我"),
      ("心","冥想指南","数息·标注·带回，寻伺的日用版","其险：多加一个「我在带回」，又一层"),
      ("身","放松术","撤多余用力；十秒不想事，可验知≠想","其险：把「松」当功夫，越松越昏")]
y0=100; h=46; gapv=26
for i,(lay,mu,yong,xian) in enumerate(rows):
    y=y0+i*(h+gapv)
    f.rect(96,y,596,h,stroke=LINE,lw=.8)
    f.t(112,y+27,lay,13,OCH,'start')
    f.line(140,y+8,140,y+h-8,color=LINE,lw=.8)
    f.t(160,y+27,mu,12,INK,'start')
    f.t(292,y+27,yong,10.5,INK,'start')
    f.t(292,y+41,xian,9,LG,'start')
# 左轴：由粗而细
f.arr(72,y0+h+gapv*3+h-8,72,y0+6,color=OCH,lw=1.1)
f.t(60,y0+h+gapv*3+h+2,"粗",9,LG,'end')
f.t(60,y0+12,"细",9,LG,'start')
f.t(96,y0+3*(h+gapv)+h+26,"四术各成一梯，皆在所观与所行一侧；无一在观者一侧。",11,BR,'start')
f.concl("松·数·观·监：都是梯子，没有一样是证人")
f.save("docs/assets")
print("ok")
