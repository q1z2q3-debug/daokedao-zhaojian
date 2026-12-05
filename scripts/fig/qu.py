import sys
sys.path.insert(0,"/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig,P,INK,OCH,BR,LINE,LG

# 图一 全书一线
g=Fig("全书一线","yizhang")
g.t(90,112,"十三章，一条线：都在问「谁在取」。",11,BR,'start')
g.line(80,286,690,286,color=BR,lw=1.2)
vol=[("卷一　见","人命·呼吸·观呼吸",120),("卷二　我","我是谁",248),
     ("卷三　观","能·所·念·灭",376),("卷四　照","五蕴·空·度",504),
     ("卷五　愿","地藏·一切·取",632)]
for name,sub,x in vol:
    g.dot(x,286,3.5,INK)
    g.t(x,262,name,9.5,INK)
    g.t(x,312,sub,8.5,LG)
g.t(380,178,"取",17,OCH)
g.t(380,200,"全书的枢纽",8.5,LG)
g.line(380,210,380,240,color=OCH,lw=.9,dash="3 3")
g.t(90,372,"卷一认苦，卷二拆我，卷三观能所，卷四照空，卷五问愿——都落在取。",9,LG,'start')
g.t(90,394,"取在，则苦有把手；取尽，则苦无所依。",9,LG,'start')
g.concl("一取字，贯十三章")
g.save("docs/assets")

# 图二 取之三态
h=Fig("取之三态","qusan")
h.t(90,116,"一个字，三个动作：见、舍、度。",11,BR,'start')
h.rect(96,176,168,120,stroke=LINE,lw=1.0)
h.t(180,208,"见",15,INK); h.t(180,238,"见取即照",10,BR); h.t(180,264,"看见「我的」这一层",8.5,LG)
h.arr(272,236,314,236,color=BR,lw=.9)
h.rect(322,176,168,120,stroke=LINE,lw=1.0)
h.t(406,208,"舍",15,INK); h.t(406,238,"舍取非弃事",10,BR); h.t(406,264,"松的是「我的」",8.5,LG)
h.arr(498,236,540,236,color=BR,lw=.9)
h.rect(548,176,168,120,stroke=OCH,lw=1.1)
h.t(632,208,"度",15,OCH); h.t(632,238,"取尽苦无依",10,OCH); h.t(632,264,"非搬苦，是撤取",8.5,LG)
h.t(96,344,"三态不是三步功，是同一件事的三个说法。",9,BR,'start')
h.t(96,366,"看见处即舍处，舍尽处即度处。",9,LG,'start')
h.t(96,402,"反例：见而不舍，是知识；舍而不见，是压抑；度而不见不舍，是慈善。",9,LG,'start')
h.concl("见处即舍处，舍处即度处")
h.save("docs/assets")
print("ok")
