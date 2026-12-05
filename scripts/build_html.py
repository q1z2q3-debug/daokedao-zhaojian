#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""润泽说 道可道之照见 · 单册阅读版构建脚本

零依赖版：取 book/src/ 各章 HTML 的 <div class="page"> 内正文，按 scripts/manifest.txt
次序合成一册自包含 HTML（零外链、零脚本）。

用法：
    python3 scripts/build_html.py            # 生成 book/…阅读版.html
    python3 scripts/build_html.py --docs     # 同时写入 docs/book.html
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "book", "src")
MANIFEST = os.path.join(ROOT, "scripts", "manifest.txt")
OUT = os.path.join(ROOT, "book", "润泽说 道可道之照见·阅读版.html")
DOCS = os.path.join(ROOT, "docs", "book.html")

TITLE = "照见"
FULL = "润泽说 道可道之照见"
SUB = "集 成 · 通 识 · 义 理 为 主"

COVER = """<div class="cover">
  <div class="cv-series">润 泽 说　道 可 道</div>
  <div class="cv-main">
    <div class="cv-col">
      <span>三心不得</span><span>当下可转</span>
    </div>
    <div class="cv-center">
      <div class="cv-title">照见</div>
      <div class="cv-seal">照</div>
    </div>
    <div class="cv-col">
      <span>一息即命</span><span>命在几间</span>
    </div>
  </div>
  <div class="cv-sub">%s</div>
  <div class="cv-meta">底本　四十二章经　第三十八章<br>参证　金刚经　中论<br>二〇二六年十二月</div>
</div>

<div class="titlepage">
  <div class="tp-series">润泽说　道可道</div>
  <div class="tp-title">照　见</div>
  <div class="tp-rule"></div>
  <div class="tp-motto">一息之内　照见五蕴</div>
  <div class="tp-meta">卷首　纲　　卷一　命　　卷二　我<br>卷三　观　　卷四　空　　卷五　愿<br>卷六　行　　卷七　验<br>二〇二六年十二月　初版</div>
</div>
""" % SUB

CSS = """
:root{--paper:#F7F4EE;--paper2:#F1ECE0;--ink:#25211D;--ink2:#4A443C;--red:#994433;--line:#D6CEBE}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Songti SC","Source Han Serif SC","Noto Serif CJK SC","STSong",serif;font-size:17.5px;line-height:2.0}
.page{max-width:800px;margin:0 auto;padding:56px 34px 72px;scroll-margin-top:12px}
.top{border-bottom:2px solid var(--ink);padding-bottom:20px}
.series{font-size:12.5px;letter-spacing:.3em;color:var(--red)}
h1{font-size:26px;line-height:1.5;margin:14px 0 8px;font-weight:600;letter-spacing:.03em}
.sub{font-size:13.5px;color:var(--ink2);letter-spacing:.04em}
.sec{margin:46px 0 0;border-top:1px solid var(--line);padding-top:14px}
.sec .lb{font-size:12px;letter-spacing:.24em;color:var(--red)}
.sec h2{font-size:18px;margin:6px 0 0;font-weight:600;letter-spacing:.05em}
table.sixteen td:first-child,table.sixteen th:first-child{width:38px}
.sec h3{font-size:15.5px;margin:30px 0 4px;font-weight:600;letter-spacing:.06em;color:#4A443C}
p{margin:0 0 15px;text-align:justify}
em{font-style:normal;background:linear-gradient(transparent 62%,#EBD9CB 62%)}
b{font-weight:600}
.sutra{margin:22px 0 26px;padding:22px 26px 20px;border-left:4px solid var(--red);background:var(--paper2);font-size:18.5px;line-height:2.05;letter-spacing:.04em}
.sutra .n{display:block;font-size:11.5px;letter-spacing:.22em;color:var(--red);margin-bottom:10px}
.q{margin:20px 0;padding:16px 22px 12px;border-left:3px solid #B08A6E;background:#F4EDE2;font-size:15.5px}
.q .n{display:block;font-size:11px;letter-spacing:.2em;color:var(--red);margin-bottom:6px}
table{border-collapse:collapse;width:100%;margin:18px 0 10px;font-size:14px}
th,td{border:1px solid var(--line);padding:8px 9px;text-align:left;line-height:1.75}
th{background:var(--paper2);font-weight:600}
td:first-child,th:first-child{width:78px;white-space:nowrap}
.an{margin:26px 0 0;padding:18px 22px;background:#F4E9DF;border:1px solid #E3D2C2}
.an .h{font-size:12px;letter-spacing:.22em;color:var(--red);margin-bottom:8px}
.an p{font-size:15px;margin-bottom:10px}

figure{margin:26px 0 30px;text-align:center}
figure img{max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid var(--line);background:#FBF8F2}
figcaption{font-size:12.5px;color:var(--ink2);margin-top:10px;letter-spacing:.04em;line-height:1.9}
figure.glyph{margin:22px 0 26px}
figure.glyph img{width:230px;max-width:100%;border:0;background:none}
.links{font-size:13px;margin:14px 0 18px}
.links a{color:var(--red);text-decoration:none;border-bottom:1px solid var(--line)}
.links a:hover{border-bottom-color:var(--red)}
.foot{margin-top:32px;padding-top:14px;border-top:1px solid var(--line);font-size:12.5px;color:var(--ink2);line-height:1.9}
.cover{min-height:100vh;max-width:800px;margin:0 auto;padding:72px 34px 56px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:clamp(28px,7vh,64px);text-align:center;page-break-after:always}
.cv-series{font-size:13px;letter-spacing:.34em;color:var(--red)}
.cv-main{display:flex;align-items:flex-start;justify-content:center;gap:clamp(20px,6vw,60px)}
.cv-col{display:flex;flex-direction:row-reverse;gap:clamp(9px,2.4vw,18px);padding-top:6px}
.cv-col span{writing-mode:vertical-rl;font-size:clamp(12.5px,3.4vw,15px);line-height:1.9;letter-spacing:.14em;color:var(--ink2)}
.cv-center{display:flex;flex-direction:column;align-items:center;gap:clamp(18px,4vh,34px)}
.cv-title{font-size:clamp(56px,15vw,80px);line-height:1.02;font-weight:600;letter-spacing:.22em;writing-mode:vertical-rl;height:clamp(200px,54vw,286px);text-align:center}
.cv-seal{width:clamp(34px,9vw,44px);height:clamp(34px,9vw,44px);border:2px solid var(--red);color:var(--red);font-size:clamp(17px,4.6vw,22px);line-height:clamp(30px,8vw,40px);text-align:center}
.cv-sub{font-size:clamp(11.5px,3.1vw,13px);letter-spacing:.3em;color:var(--ink2)}
.cv-meta{font-size:clamp(11px,3vw,12px);line-height:2.1;color:var(--ink2);letter-spacing:.06em}
.titlepage{max-width:800px;margin:0 auto;min-height:100vh;padding:0 34px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;text-align:center;page-break-after:always}
.tp-series{font-size:12px;letter-spacing:.36em;color:var(--red)}
.tp-title{font-size:clamp(34px,9vw,46px);font-weight:600;letter-spacing:.34em;text-indent:.34em}
.tp-rule{width:46px;border-top:1px solid var(--red)}
.tp-motto{font-size:13.5px;letter-spacing:.24em;color:var(--ink2)}
.tp-meta{margin-top:26px;font-size:11.5px;line-height:2.2;letter-spacing:.1em;color:var(--ink2)}
.toc{margin:40px 0 0;border-top:1px solid var(--line);padding-top:18px}
.toc h2{font-size:18px;margin:0 0 14px}
.toc li{list-style:none;font-size:15px;line-height:2.1;color:var(--ink)}
.toc a{color:inherit;text-decoration:none;display:block;padding:2px 0;border-bottom:1px solid transparent}
.toc a:hover,.toc a:focus{border-bottom-color:var(--line);color:var(--red)}
.totoc{margin:44px 0 0;padding-top:16px;border-top:1px solid var(--line);text-align:center;font-size:12.5px;letter-spacing:.18em}
.totoc a{color:var(--ink2);text-decoration:none}
.totoc a:hover{color:var(--red)}
.toc .vol{font-size:12.5px;letter-spacing:.2em;color:var(--red);margin:16px 0 6px}
hr.ruler{border:0;border-top:1px solid var(--line);margin:44px 0 0}
@media(max-width:660px){
.page{padding:32px 18px 72px}h1{font-size:20px}table{font-size:13px}
figure{overflow-x:auto;-webkit-overflow-scrolling:touch;margin-left:-18px;margin-right:-18px;padding:0 18px 4px}
figure img{width:740px;max-width:none;margin:0}
figure.glyph{overflow:visible;margin-left:0;margin-right:0;padding:0}
figure.glyph img{width:230px;max-width:100%;margin:0 auto}
figure::-webkit-scrollbar{height:3px}
figure::-webkit-scrollbar-thumb{background:var(--line);border-radius:2px}
figure figcaption{position:sticky;left:0;width:calc(100vw - 78px);text-align:center}
figure:not(.glyph) figcaption::after{content:"（可横滑看全图）";color:var(--red);font-size:10.5px;letter-spacing:0}
.cover{padding:56px 24px 44px;gap:34px}}
"""

def body_of(path):
    s = open(path, encoding='utf-8').read()
    i = s.find('<div class="page">')
    j = s.rfind('</div>')
    body = s[i + len('<div class="page">'):j] if i >= 0 else s
    # 去掉章内挂尾
    return body.strip()

def main():
    rows = []
    for line in open(MANIFEST, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        part, title, fn = line.split('|')
        rows.append((part, title, fn))

    toc, parts = [], []
    seen = set()
    n = 0
    for part, title, fn in rows:
        n += 1
        cid = 'ch%d' % n
        if part not in seen:
            seen.add(part)
            toc.append('<div class="vol">%s</div>' % part)
        toc.append('<li><a href="#%s"><span class="tn">%s</span></a></li>' % (cid, title))
        body = body_of(os.path.join(SRC, fn))
        body = re.sub(r'<div class="series">[\s\S]*?</div>', '', body)
        body = re.sub(r'<div class="sub">[\s\S]*?</div>', '', body)
        body += '\n<div class="totoc"><a href="#toc">↑ 目　录</a></div>'
        parts.append('<div class="page" id="%s">\n<hr class="ruler">\n' % cid + body + '\n</div>')

    doc = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<style>%s</style>
</head>
<body>
%s
<div class="page" id="toc">
<div class="toc">
<h2>目　录</h2>
%s
</div>
</div>
%s
</body>
</html>
""" % (FULL, CSS, COVER, '\n'.join(toc), '\n'.join(parts))

    open(OUT, 'w', encoding='utf-8').write(doc)
    print('写出：%s（%d 字节，%d 目）' % (OUT, len(doc.encode()), len(rows)))
    if '--docs' in sys.argv:
        os.makedirs(os.path.join(ROOT, 'docs'), exist_ok=True)
        open(DOCS, 'w', encoding='utf-8').write(doc)
        print('写出：%s' % DOCS)

if __name__ == '__main__':
    main()
