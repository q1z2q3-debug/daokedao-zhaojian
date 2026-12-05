# 润泽说 道可道之照见

「禅修集大成」丛书第一部。以《四十二章经》「人命在几间」一问开篇，以《心经》「照见五蕴皆空」为一经之纲，融南传、汉传、藏传三系修法与今人认知科学，通识为主，不作课程。

## 现状

- 卷一 见（完成）；卷二 我（完成）；卷三 观（完成）；卷四 照（进行中）
- 卷四第三章《度一切苦厄》4,710 汉字；十一节（问·苦·取·六·骨·差·度·谁·险·校·手）；含三系共通骨架表与藏传六苦；图 `gujia.svg`、`sanku.svg`。
- 卷四第二章《空亦复空》4,794 汉字；十一节（问·病·药·三句·筏·二空·出·险·校·位·手）；图 `kongjian.svg`、`sanju.svg`。
- 卷四第一章《照见五蕴》5,080 汉字；十一节（起·照·五·蕴·皆·空·苦·见·险·校·手）；图 `wuyun.svg`、`kong.svg`。
- 前篇《什么是呼吸？》6,563 汉字；十一节＋三层脑附说，含「三层脑：一息穿过三层」；图 `scripts/fig/sancengnao.svg`、`scripts/fig/sanmai.svg`、`scripts/fig/zizhu.svg`、`scripts/fig/sibu.svg`。
- 卷一第三章《观呼吸》3,001 汉字；十节九关口（所缘·数·随·止·相·盖·支·出·观）；图 `scripts/fig/cap16.svg`、`scripts/fig/cap5.svg`（base64 内嵌）。
- 卷三第四章《观灭》5,070 汉字；十一节（问·义·破·存·相·因·无·尽·险·校·手）；含「任持自性，轨生物解」深度解读；图 `fayi.svg`、`shengmie.svg`。
- 卷三第三章《观念》4,886 汉字；十一节（拆·念·观·合·二·四·来·法·险·校·手）；图 `wuchang.svg`、`niannian.svg`。
- 卷三第二章《观所》7,388 汉字；十一节（问·三·细·位·变·生·染·药·险·校·手）；图 `sanxiang.svg`、`yao.svg`、`liumen.svg`。第三节为六妙门与十六特胜详解（含六门证相：成相·相似·简别）。
- 卷三第一章《谁在观》5,443 汉字；十一节（问·辨·退·层·动·息·验·偏·归·校·手）；图 `tuisan.svg`、`nengsuo.svg`（base64 内嵌）。
- 卷二第一章《我是谁》6,374 汉字；十一节（问·器·**字**·结·逐层·音·空·偏·归·手·结），第三节「三个『我』：自、我、己」为汉字文化增补；图 `docs/assets/cup.png`、`pipe.png`、`sankong.svg`、`ziwoji.svg`、`glyph_zi/wo/ji.svg`（base64 内嵌）。

## 正册结构

| 卷 | 章 | 源文 |
| --- | --- | --- |
| 卷一 | 第一章　生命几何？ | `book/src/第一章-人命在几间.html` |
| 卷一 | 第二章　什么是呼吸？ | `book/src/第二章-什么是呼吸.html` |
| 卷一 | 第三章　观呼吸 | `book/src/第三章-观呼吸.html` |
| 卷二 | 第一章　我是谁 | `book/src/卷二-我是谁.html` |
| 卷三 | 第一章　谁在观 | `book/src/卷三-谁在观.html` |
| 卷三 | 第二章　观所 | `book/src/卷三-第二章-观所.html` |
| 卷三 | 第三章　观念 | `book/src/卷三-第三章-观念.html` |
| 卷三 | 第四章　观灭 | `book/src/卷三-第四章-观灭.html` |
| 卷四 | 第一章　照见五蕴 | `book/src/卷四-第一章-照见五蕴.html` |
| 卷四 | 第二章　空亦复空 | `book/src/卷四-第二章-空亦复空.html` |
| 卷四 | 第三章　度一切苦厄 | `book/src/卷四-第三章-度一切苦厄.html` |
- 附录甲《吐纳法详表》2,409 汉字；八法逐条·速查表·红区·二十分钟次第。
- 第一章《生命几何？》6,912 汉字；十六节；一书一目。
- 别篇《我是谁》4,652 汉字；十节，另附「器之图说」（两只三维器，杯以容、管以通）与「三层空」图；图见 `scripts/fig/sankong.svg`。
- 三维器：`docs/cup3d.html`（杯）／`docs/pipe3d.html`（管，壁厚可调）／`docs/jianjie.html`（十二看讲解）。

## 结构

```
book/src/      各章单文件 HTML（唯一排版源）
book/          ＊·阅读版.html（构建产物）
scripts/       build_html.py、manifest.txt
docs/          Pages 站点（main:/docs）
```

## 构建

```
python3 scripts/build_html.py --docs
```

## 许可

正文 CC BY-NC-SA 4.0；scripts/ MIT。
