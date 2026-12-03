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
  <div class="cv-title">照见</div>
  <div class="cv-gatha-r">一息即命<br>命在几间</div>
  <div class="cv-gatha-l">三心不得<br>当下可转</div>
  <div class="cv-seal">照</div>
  <div class="cv-sub">%s</div>
  <div class="cv-meta">底本　四十二章经　第三十八章<br>参证　金刚经　中论<br>二〇二六年十二月</div>
</div>
""" % SUB

CSS = """
:root{--paper:#F7F4EE;--paper2:#F1ECE0;--ink:#25211D;--ink2:#4A443C;--red:#994433;--line:#D6CEBE}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Songti SC","Source Han Serif SC","Noto Serif CJK SC","STSong",serif;font-size:17.5px;line-height:2.0}
.page{max-width:800px;margin:0 auto;padding:56px 34px 110px}
.top{border-bottom:2px solid var(--ink);padding-bottom:20px}
.series{font-size:12.5px;letter-spacing:.3em;color:var(--red)}
h1{font-size:26px;line-height:1.5;margin:14px 0 8px;font-weight:600;letter-spacing:.03em}
.sub{font-size:13.5px;color:var(--ink2);letter-spacing:.04em}
.sec{margin:46px 0 0;border-top:1px solid var(--line);padding-top:14px}
.sec .lb{font-size:12px;letter-spacing:.24em;color:var(--red)}
.sec h2{font-size:18px;margin:6px 0 0;font-weight:600;letter-spacing:.05em}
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
.foot{margin-top:32px;padding-top:14px;border-top:1px solid var(--line);font-size:12.5px;color:var(--ink2);line-height:1.9}
.cover{min-height:92vh;max-width:800px;margin:0 auto;padding:86px 40px 40px;position:relative;text-align:center;page-break-after:always}
.cv-series{font-size:13px;letter-spacing:.34em;color:var(--red);margin-bottom:46px}
.cv-title{font-size:82px;line-height:1.0;font-weight:600;letter-spacing:.26em;writing-mode:vertical-rl;margin:0 auto;height:300px;text-align:center}
.cv-gatha-r{position:absolute;right:110px;top:158px;writing-mode:vertical-rl;font-size:15px;line-height:2.4;color:var(--ink2);letter-spacing:.1em}
.cv-gatha-l{position:absolute;left:110px;top:158px;writing-mode:vertical-rl;font-size:15px;line-height:2.4;color:var(--ink2);letter-spacing:.1em}
.cv-seal{position:absolute;left:50%;margin-left:-21px;top:492px;width:42px;height:42px;border:2px solid var(--red);color:var(--red);font-size:22px;line-height:38px;text-align:center}
.cv-sub{margin-top:86px;font-size:13px;letter-spacing:.3em;color:var(--ink2)}
.cv-meta{margin-top:36px;font-size:12px;line-height:2.1;color:var(--ink2);letter-spacing:.06em}
.toc{margin:40px 0 0;border-top:1px solid var(--line);padding-top:18px}
.toc h2{font-size:18px;margin:0 0 14px}
.toc li{list-style:none;font-size:15px;line-height:2.1;color:var(--ink)}
.toc .vol{font-size:12.5px;letter-spacing:.2em;color:var(--red);margin:16px 0 6px}
hr.ruler{border:0;border-top:1px solid var(--line);margin:64px 0 0}
@media(max-width:660px){.page{padding:32px 18px 80px}h1{font-size:20px}table{font-size:13px}
.cv-title{font-size:52px;height:250px}.cv-gatha-r{left:36px;top:130px;font-size:13px}.cv-gatha-l{right:36px;top:130px;font-size:13px}.cv-seal{top:352px}}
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
    for part, title, fn in rows:
        if part not in seen:
            seen.add(part)
            toc.append('<div class="vol">%s</div>' % part)
        toc.append('<li>%s</li>' % title)
        body = body_of(os.path.join(SRC, fn))
        body = re.sub(r'<div class="series">[\s\S]*?</div>', '', body)
        body = re.sub(r'<div class="sub">[\s\S]*?</div>', '', body)
        parts.append('<div class="page">\n<hr class="ruler">\n' + body + '\n</div>')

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
<div class="page">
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
