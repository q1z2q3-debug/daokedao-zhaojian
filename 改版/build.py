# 改版读本构建：md → 单文件 HTML（含目录、上标注、章末小字注）
import re, sys, pathlib
ORDER = [
    ("01-纲.md", "纲：这本书怎么走"),
    ("03-一进-人命在几间.md", "一进　人命在几间"),
    ("04-行一-先承认你在别处.md", "行一　先承认你在别处"),
    ("02-样章-数到数变得多余.md", "行一　数到数变得多余"),
    ("05-行一-跟着走.md", "行一　跟着走"),
    ("06-行一-站住.md", "行一　站住"),
    ("07-附录-坐法问答.md", "附录　坐法问答"),
    ("08-行二-站住之后回头看.md", "行二　站住之后回头看"),
    ("09-行二-看见它自己散.md", "行二　看见它自己散"),
    ("10-行二-散也不执.md", "行二　散也不执"),
    ("11-附录-念字三层.md", "附录　「念」字三层"),
    ("12-行三-从自己身上挪开一步.md", "行三　从自己身上挪开一步"),
    ("13-行三-这一步不肯只为自己.md", "行三　这一步不肯只为自己"),
    ("14-行三-把它排进今天.md", "行三　把它排进今天"),
    ("15-一出-何者是过路风景.md", "一出　何者是过路风景"),
    ("16-一出-走岔了怎么回来.md", "一出　走岔了怎么回来"),
    ("17-一出-回头.md", "一出　回头"),
    ("18-附录-凡例与出处.md", "附录　凡例与出处"),
]
def inline(s):
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(https?://[^\s<（），。；]+)', r'<span class="url">\1</span>', s)
    s = s.replace('<i>', '<i class="src">')
    return s
def conv(md):
    out=[]; inlist=None; infoot=False; first_h1=True
    for raw in md.splitlines():
        l=raw.rstrip()
        if infoot:
            if l.startswith('</div>'): out.append('</div>'); infoot=False
            elif l.strip(): out.append('<p>%s</p>' % inline(l))
            continue
        if l.startswith('<div class="foot">'): out.append('<div class="foot">'); infoot=True; continue
        if not l.strip():
            if inlist: out.append('</%s>' % inlist); inlist=None
            continue
        if inlist and not re.match(r'^[-*] ', l): out.append('</%s>' % inlist); inlist=None
        if l.startswith('# '):
            out.append('<h1>%s</h1>' % l[2:])
        elif l.startswith('## '):
            t = l[3:]
            t = t.replace(' § ', '　<span class="sep">·</span>　')
            out.append('<h2>%s</h2>' % t)
        elif l.startswith('### '): out.append('<h3>%s</h3>' % l[4:])
        elif l.startswith('> '): out.append('<p class="bq">%s</p>' % inline(l[2:]))
        elif re.match(r'^[-*] ', l):
            if inlist != 'ul': out.append('<ul>'); inlist='ul'
            out.append('<li>%s</li>' % inline(l[2:]))
        elif re.match(r'^\d+\. ', l):
            if inlist != 'ol': out.append('<ol>'); inlist='ol'
            out.append('<li>%s</li>' % inline(re.sub(r'^\d+\. ', '', l)))
        else: out.append('<p>%s</p>' % inline(l))
    if inlist: out.append('</%s>' % inlist)
    return '\n'.join(out)
CSS = '''body{margin:0;background:#F7F4EE;color:#25211D;font-family:"Songti SC","Noto Serif CJK SC","Source Han Serif SC",serif;font-size:17.5px;line-height:2.05}
.w{max-width:660px;margin:0 auto;padding:52px 26px 96px}
h1{font-size:26px;text-align:center;margin:56px 0 4px;letter-spacing:2px;font-weight:600}
h1:first-of-type{margin-top:8px}
h2{font-size:19px;margin:44px 0 12px;border-left:3px solid #994433;padding-left:10px;font-weight:600}
h3{font-size:17.5px;margin:26px 0 8px;font-weight:600;color:#3a322a}
p{margin:0 0 14px;text-align:justify}
p.bq{margin:10px 0;padding-left:14px;border-left:2px solid #d8cfc0;color:#5b5147;font-size:16.5px}
ul,ol{margin:0 0 16px 22px;padding:0}
li{margin:4px 0}
b{font-weight:700;color:#1f1b17}
.foot{margin:40px 0 8px;padding-top:14px;border-top:1px solid #ddd3c4;font-size:13.5px;color:#6d6357;line-height:1.85}
.foot p{margin:0 0 8px;padding-left:2.2em;text-indent:-2.2em}
.foot p:first-child{text-indent:0;padding-left:0;letter-spacing:3px;color:#8a7d6d;margin-bottom:10px}
.foot i.src{font-style:normal;display:block;margin-top:10px;padding-top:8px;border-top:1px dashed #ddd3c4;color:#8a7d6d}
.url{color:#8a7d6d;word-break:break-all}
.sep{color:#b9ae9c}
.cover{text-align:center;padding:60px 0 20px;border-bottom:1px solid #ddd3c4;margin-bottom:20px}
.cover .t{font-size:30px;letter-spacing:4px;font-weight:600}
.cover .s{margin-top:10px;color:#8a7d6d;font-size:14px;letter-spacing:2px}
.toc{margin:18px 0 40px;font-size:15.5px;line-height:2.2;color:#4a4137}
.toc div{border-bottom:1px dotted #e0d7c8}
'''
def main():
    parts=['<div class="cover"><div class="t">润泽说　道可道之照见</div><div class="s">读本样张 · 一进 · 行一 · v1.0.0-beta1</div></div>']
    parts.append('<div class="toc">' + ''.join('<div>%s</div>' % n for _, n in ORDER) + '</div>')
    total=0
    for f, _ in ORDER:
        md = pathlib.Path(f).read_text(encoding='utf-8')
        total += len(re.findall(r'[\u4e00-\u9fff]', md))
        parts.append(conv(md))
    html = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>润泽说 道可道之照见 · 读本样张</title><style>{CSS}</style></head><body><div class="w">
{"".join(parts)}
</div></body></html>'''
    pathlib.Path('读本样张.html').write_text(html, encoding='utf-8')
    print('汉字合计', total)
if __name__ == '__main__': main()
