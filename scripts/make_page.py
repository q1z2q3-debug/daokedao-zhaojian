#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 book/src 生成单章独立页 docs/<slug>.html（含导航条与图横滑 CSS）"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "book", "src")
DOCS = os.path.join(ROOT, "docs")

NAV = [("gang", "纲"), ("shengming", "生命几何"), ("huxi", "什么是呼吸"),
       ("guanhuxi", "观呼吸"), ("tuna", "吐纳详表"), ("woshi", "我是谁"),
       ("wuyunfeng", "五蕴与缝"), ("liangnan", "无我的两难"), ("sheizai", "谁在"),
       ("guansuo", "观所"), ("liumen", "六门与十六事"), ("guannian", "观念"), ("guannie", "观灭"),
       ("wuyun", "五蕴"), ("kongkong", "空与空"), ("duku", "度一切苦厄"),
       ("dizang", "地藏之度"), ("duyiqie", "「一切」之度"), ("qu", "取字"),
       ("duansheli", "断舍离"), ("bazhengdao", "八正道"), ("sanxue", "三学"),
       ("liushi", "一日六时"), ("yanxiang", "验相"), ("qilu", "歧路与止观病"), ("tixi", "体系表"),
       ("siliang", "四量")]

def navline(active):
    parts = []
    for slug, name in NAV:
        if slug == active:
            parts.append('<b>%s</b>' % name)
        else:
            parts.append('<a href="%s.html">%s</a>' % (slug, name))
    return ('<div class="navline" style="line-height:2.0;font-size:12.5px;color:#4A443C;'
            'border-bottom:1px solid #D6CEBE;padding-bottom:10px;margin-bottom:6px">'
            + '<span class="sep">·</span>'.join(parts) + '</div>')

FIGCSS = """figure{overflow-x:auto}
figure img{width:740px;max-width:none;height:auto}
figcaption{position:sticky;left:0}
.navline{display:block}
.navline a{color:#994433;text-decoration:none}
.navline .sep{margin:0 6px;color:#B9AE9C}
"""

def build(slug, src_name):
    s = open(os.path.join(SRC, src_name), encoding="utf-8").read()
    s = s.replace(".navline{display:none}", FIGCSS)
    s = re.sub(r'<div class="top">', '<div class="top">\n' + navline(slug), s, count=1)
    open(os.path.join(DOCS, slug + ".html"), "w", encoding="utf-8").write(s)
    print("docs/%s.html" % slug)

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
