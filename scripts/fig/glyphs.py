# -*- coding: utf-8 -*-
"""甲骨构意示意小图：自（鼻）、我（兵器）、己（绳）。仅示意构形，非拓本摹写。"""
import os
W, H = 220, 258
PAPER = "#F7F4EE"; INK = "#25211D"; OCH = "#994433"; LG = "#8A8177"; BR = "#7C6D5C"
FONT = 'font-family="Songti SC, Noto Serif CJK SC, serif"'
HERE = os.path.dirname(os.path.abspath(__file__))

def head(t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
            f'<rect x="4" y="4" width="{W-8}" height="{H-8}" fill="{PAPER}" stroke="{BR}" stroke-width="1"/>\n'
            f'<rect x="11" y="11" width="{W-22}" height="{H-22}" fill="none" stroke="#DCD5C8" stroke-width="0.7"/>\n'
            f'<text x="{W/2}" y="40" font-size="10" fill="{OCH}" text-anchor="middle" letter-spacing="3" {FONT}>{t}</text>\n')

def foot(n):
    return (f'<line x1="34" y1="214" x2="{W-34}" y2="214" stroke="#DCD5C8" stroke-width="0.8"/>\n'
            f'<text x="{W/2}" y="234" font-size="8.4" fill="{LG}" text-anchor="middle" {FONT}>{n}</text>\n'
            '</svg>\n')

def save(name, body, title, note):
    open(os.path.join(HERE, name + ".svg"), "w", encoding="utf-8").write(head(title) + body + foot(note))

G = f'stroke="{INK}" fill="none" stroke-linecap="round" stroke-linejoin="round"'

# 自：鼻之正面
zi = f'''<g {G} stroke-width="1.9">
<path d="M110,56 C102,56 96,64 94,78 L82,132 C78,146 82,160 92,167 C97,171 104,174 110,174 C116,174 123,171 128,167 C138,160 142,146 138,132 L126,78 C124,64 118,56 110,56 Z"/>
<path d="M104,70 C101,96 99,128 100,160" stroke-width="1.4"/>
<path d="M116,70 C119,96 121,128 120,160" stroke-width="1.4"/>
<path d="M92,156 Q110,166 128,156" stroke-width="1.3"/>
<path d="M97,166 Q102,159 107,166" stroke-width="1.5"/>
<path d="M113,166 Q118,159 123,166" stroke-width="1.5"/>
</g>
<text x="150" y="106" font-size="7.6" fill="{OCH}" {FONT}>鼻梁</text>
<text x="148" y="150" font-size="7.6" fill="{OCH}" {FONT}>鼻翼</text>'''
save("glyph_zi", zi, "自 · 象鼻形", "构意示意 · 非拓本摹写")

# 我：长柄三锋
wo = f'''<g {G}>
<path d="M110,192 L110,84" stroke-width="4.6" stroke="{BR}"/>
<path d="M110,192 L110,84" stroke-width="1.6"/>
<path d="M91,84 L129,84" stroke-width="4.2" stroke="{BR}"/>
<path d="M91,84 L129,84" stroke-width="1.5"/>
<path d="M110,84 L110,46" stroke-width="4.4" stroke="{BR}"/>
<path d="M110,84 L110,46" stroke-width="1.6"/>
<path d="M91,84 L74,48" stroke-width="4.2" stroke="{BR}"/>
<path d="M91,84 L74,48" stroke-width="1.5"/>
<path d="M129,84 L146,48" stroke-width="4.2" stroke="{BR}"/>
<path d="M129,84 L146,48" stroke-width="1.5"/>
<path d="M79,68 L92,76" stroke-width="1.2"/><path d="M141,68 L128,76" stroke-width="1.2"/>
<path d="M102,192 C102,203 118,203 118,192" stroke-width="1.6"/>
</g>
<text x="150" y="62" font-size="7.6" fill="{OCH}" {FONT}>三锋</text>
<text x="150" y="150" font-size="7.6" fill="{OCH}" {FONT}>长柄</text>'''
save("glyph_wo", wo, "我 · 象兵器", "构意示意 · 非拓本摹写")

# 己：绳之缴绕（双线示绳）
rope = "M152,64 C118,64 92,64 82,68 C71,73 73,86 84,91 C97,97 97,111 82,113 C69,115 63,122 63,132 C63,146 72,154 86,154 L144,154"
ji = f'''<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="{rope}" stroke="{BR}" stroke-width="5.4"/>
<path d="{rope}" stroke="{INK}" stroke-width="1.6"/>
<circle cx="152" cy="64" r="3.2" fill="{INK}" stroke="none"/>
<circle cx="144" cy="154" r="3.2" fill="{INK}" stroke="none"/>
</g>
<text x="110" y="188" font-size="7.6" fill="{OCH}" text-anchor="middle" {FONT}>一绳之屈曲，可收可解</text>'''
save("glyph_ji", ji, "己 · 象绳缴绕", "构意示意 · 非拓本摹写")

for f in ["glyph_ji2.svg"]:
    p = os.path.join(HERE, f)
    if os.path.exists(p): os.remove(p)
print("ok")
