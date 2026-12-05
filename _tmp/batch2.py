# -*- coding: utf-8 -*-
import re,base64
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(p,a,b,label):
    s=rd(p)
    if a not in s:
        print('skip',label); return
    wr(p,s.replace(a,b,1)); print('ok',label)

# 断舍离
p='book/src/卷六-第一章-断舍离.html'
rep(p,'<div class="series">润泽说　道可道之照见　卷五　愿</div>','<div class="series">润泽说　道可道之照见　卷六　行</div>','series')
rep(p,'<title>第四章　断舍离','<title>第一章　断舍离','title')
rep(p,'<h1>第四章　断舍离','<h1>第一章　断舍离','h1')
rep(p,'<h2>四险：清爽成新取、以扔代修、责人、反弹</h2>','<h2>五险：清爽成新取、以扔代修、责人、反弹、以断舍离代戒律</h2>','险题')
rep(p,'、四险与三判据三反证','、五险与三判据三反证','foot险数')

# 八正道
p='book/src/卷六-第二章-八正道.html'
rep(p,'<div class="series">润泽说　道可道之照见　卷五　愿</div>','<div class="series">润泽说　道可道之照见　卷六　行</div>','series')
rep(p,'<title>第五章　八正道','<title>第二章　八正道','title')
rep(p,'<h1>第五章　八正道','<h1>第二章　八正道','h1')

# 取字
p='book/src/卷五-第三章-核心一个取字.html'
rep(p,'<div class="sub">十三章走到这里，只剩下一个字','<div class="sub">一路走到这里，只剩下一个字','sub')
rep(p,'看这十三章到底是几件事。','看前面这十三章到底是几件事。','认路')
rep(p,'十三章，每一章都在同一个字上用力','前面十三章，每一章都在同一个字上用力','每章')
rep(p,'<b>十三章讲了很多','<b>前面十三章讲了很多','讲了很多')
rep(p,'<p>十三章到此收束，而修行从这一息开始','<p>主线到此收束，而修行从这一息开始','收束')
rep(p,'图一　全书一线：五卷十三章，都落在「取」','图一　全书一线：自卷一至此，都落在「取」','cap')
s=rd(p); b=base64.b64encode(open('docs/assets/yizhang.svg','rb').read()).decode()
s2=re.sub(r'<img src="data:image/svg\+xml;base64,[A-Za-z0-9+/=]+" alt="图一 全书一线">',f'<img src="data:image/svg+xml;base64,{b}" alt="图一 全书一线">',s,count=1)
wr(p,s2); print('ok fig-yizhang' if s2!=s else 'skip fig')

# 观呼吸
p='book/src/第三章-观呼吸.html'
rep(p,'<title>第二章　观呼吸</title>','<title>第三章　观呼吸</title>','title')
rep(p,'<br>所依：大安般守意经 · 中部安般念经 · 清净道论 · 六妙法门</div>',
 '<br>所据：《大安般守意经》、《中部·安般念经》、《清净道论》、《六妙法门》。本书补入者：本章诸表、断语与判据，凡属本文所立者随文标出。须辨者：六妙门与安般念之配属，古今说不一，本文取通行次第，不作定判。</div>','foot')

# 卷二第二章
p='book/src/第二章-什么是呼吸.html'
rep(p,'<br>下一篇：观呼吸的初禅修行</div>',
 '<br>所据：《素问·举痛论》《灵枢·邪客》《灵枢·五十营》《难经·一难》《金匮要略》《诸病源候论》《养性延命录》《胎息经》《瑜伽经》《哈达瑜伽之光》《太极拳论》。<br>本书补入者：呼吸四相之分判、内外息之对读与诸家比较，凡属本文所立者随文标出。<br>须辨者：中医「宗气」「元气」与瑜伽 prāṇa 非同义词，本文只作对读，不作等同。下一篇：观呼吸的初禅修行</div>','foot')

# 观灭
p='book/src/卷三-第四章-观灭.html'
rep(p,'<span class="n">《杂阿含经》雪山偈</span>','<span class="n">北本《大般涅槃经》卷十四·雪山偈</span>','偈标')
rep(p,'所据：《杂阿含经》雪山偈；','所据：雪山偈「诸行无常，是生灭法；生灭灭已，寂灭为乐」出北本《大般涅槃经》卷十四，为雪山童子半偈舍身因缘（巴利《大般涅槃经》有相应记，文句不同）；','偈foot')
rep(p,"（藏语 rang gi ngo bo 'dzin pa）。","（藏语 rang gi ngo bo 'dzin pa；此为摄类学随理路之训释，汉传唯识作「轨持」，二家可通而不必同源，不可径谓藏传即用「轨持」之文）。",'A1')

# 预告
p='book/src/卷五-第一章-地藏之度.html'
rep(p,'下一章便从这里起：<b>《不退》</b>。','这一问，落在八支的第六支——<b>正方便</b>：「专著不舍，亦不衰退」（后文《八正道》详之）。','预告1')
p='book/src/卷五-第二章-度一切苦厄.html'
rep(p,'所以下一章要讲「不退」，其根在此：','所以「不退」这件事，其根在此：','预告2a')
rep(p,'下一章便问那件最难的事：<b>这样的人，凭什么不退？</b>','而「不退」之所以可能，经里只给了四个字——<b>专著不舍</b>；八支之中，这叫正方便。','预告2b')
rep(p,'<title>第二章　度一切苦厄</title>','<title>第二章　「一切」之度</title>','title-一切')
rep(p,'<h1>第二章　度一切苦厄</h1>','<h1>第二章　「一切」之度</h1>','h1-一切')
