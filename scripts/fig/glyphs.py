# -*- coding: utf-8 -*-
"""甲骨字形摹写小图：自（鼻）、我（兵器）、己（绳）。

依拓本字形摹写（非影印、非自创构形）：
  自个形  甲192（合14872）——“尖顶、中横、两垂内钩”之型
  我个形  《甲骨文编》卷十二所收字形——“三齿、长柄、顶钩、底镦”之型
  己个形  甲2262（合22484）子组——方折“两コ相叠”之型
线条为契刻示意，粗细均匀，不作刀口震颤。
"""
import os
W, H = 240, 300
PAPER = "#F7F4EE"; INK = "#25211D"; OCH = "#994433"; LG = "#8A8177"; BR = "#7C6D5C"
FONT = 'font-family="Songti SC, Noto Serif CJK SC, serif"'
HERE = os.path.dirname(os.path.abspath(__file__))


def head(t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
            f'<rect x="4" y="4" width="{W-8}" height="{H-8}" fill="{PAPER}" stroke="{BR}" stroke-width="1"/>\n'
            f'<rect x="11" y="11" width="{W-22}" height="{H-22}" fill="none" stroke="#DCD5C8" stroke-width="0.7"/>\n'
            f'<text x="{W/2}" y="36" font-size="10" fill="{OCH}" text-anchor="middle" letter-spacing="3" {FONT}>{t}</text>\n')


def foot(n1, n2):
    return (f'<line x1="34" y1="218" x2="{W-34}" y2="218" stroke="#DCD5C8" stroke-width="0.8"/>\n'
            f'<text x="{W/2}" y="238" font-size="8.4" fill="{OCH}" text-anchor="middle" {FONT}>{n1}</text>\n'
            f'<text x="{W/2}" y="258" font-size="7.6" fill="{LG}" text-anchor="middle" {FONT}>{n2}</text>\n'
            '</svg>\n')


def save(name, body, title, n1, n2):
    open(os.path.join(HERE, name + ".svg"), "w", encoding="utf-8").write(head(title) + body + foot(n1, n2))


G = f'stroke="{INK}" fill="none" stroke-linecap="round" stroke-linejoin="round"'

# ── 自：甲192 型。尖顶一竖上出，下分两斜汇于中横，横下两垂内收，末各上钩
zi = f'''<g {G} stroke-width="3.1">
<path d="M120,54 L120,66"/>
<path d="M120,66 L148,100 L92,100 L90,144 Q90,172 104,180 L104,157"/>
<path d="M120,66 L92,100"/>
<path d="M148,100 L150,144 Q150,172 136,180 L136,157"/>
</g>
<text x="160" y="70" font-size="7.6" fill="{OCH}" {FONT}>鼻梁上端</text>
<text x="86" y="96" font-size="7.6" fill="{OCH}" text-anchor="end" {FONT}>中横</text>
<text x="160" y="152" font-size="7.6" fill="{OCH}" {FONT}>鼻翼</text>'''
save("glyph_zi", zi, "自 · 象鼻形", "尖顶 · 中横 · 两垂内钩", "摹自甲192（合14872）")

# ── 我：三齿横出、长柄、顶钩、底镦
wo = f'''<g {G} stroke-width="3.1">
<path d="M131,60 L131,189 L104,195"/>
<path d="M131,62 L153,55"/>
<path d="M131,88 L86,88 L86,102"/>
<path d="M131,112 L82,112 L82,128"/>
<path d="M131,136 L88,136 L88,150"/>
</g>
<text x="80" y="106" font-size="7.6" fill="{OCH}" text-anchor="end" {FONT}>三齿</text>
<text x="166" y="56" font-size="7.6" fill="{OCH}" {FONT}>顶钩</text>
<text x="139" y="172" font-size="7.6" fill="{OCH}" {FONT}>柄</text>'''
save("glyph_wo", wo, "我 · 象兵器", "三齿 · 长柄 · 顶钩 · 底镦", "摹自《甲骨文编》我部")

# ── 己：甲2262 型，方折两コ相叠
ji = f'''<g {G} stroke-width="3.4">
<path d="M80,72 L150,64 L154,124 L80,128 L76,184 L157,188"/>
</g>'''
save("glyph_ji", ji, "己 · 象绳缴绕", "方折两叠 · 绳之诘诎", "摹自甲2262（合22484）")

for f in ["glyph_ji2.svg"]:
    p = os.path.join(HERE, f)
    if os.path.exists(p):
        os.remove(p)
print("ok")
