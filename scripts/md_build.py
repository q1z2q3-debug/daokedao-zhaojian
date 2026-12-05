#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""母本 md → 产物 book/src/*.html。
md 是唯一母本；src HTML 由此生成。带 --check 时只比对不写，输出差异章节与退出码。"""
import re, sys, base64, pathlib, hashlib

def fig_by_hash(h, assets, alt, cap):
    src=assets/'fig'/f'{h}.svg'
    if not src.exists():
        raise FileNotFoundError('母本图缺 '+h)
    return fig(src, alt, cap)

def fig(path, alt, cap):
    b=base64.b64encode(path.read_bytes()).decode()
    return f'<figure><img src="data:image/svg+xml;base64,{b}" alt="{alt}"><figcaption>{cap}</figcaption></figure>'

def table(md_lines):
    rows=[]
    for ln in md_lines:
        if re.match(r'^\|\s*-{2,}', ln.replace(' ','')) or re.fullmatch(r'\|(\s*---\s*\|)+', ln): continue
        cells=[c.strip().replace('\\|','|') for c in ln.strip().strip('|').split(' | ')]
        rows.append(cells)
    out=['<table>']
    for i,cells in enumerate(rows):
        tag='th' if i==0 else 'td'
        out.append('<tr>'+''.join(f'<{tag}>{c}</{tag}>' for c in cells)+'</tr>')
    out.append('</table>')
    return '\n'.join(out)

def build(md, head, assets, slug):
    lines=md.split('\n')
    blocks=[]; cur=[]
    def flush():
        if cur: blocks.append('\n'.join(cur)); cur.clear()
    i=0
    while i<len(lines):
        ln=lines[i]
        if ln=='' :
            flush(); i+=1; continue
        if ln.startswith('|'):
            flush(); grp=[]
            while i<len(lines) and lines[i].startswith('|'): grp.append(lines[i]); i+=1
            blocks.append(table(grp)); continue
        if ln.startswith('@foot '):
            flush(); parts=[ln[6:]]; i+=1
            while i<len(lines) and lines[i].startswith('@| '):
                parts.append(lines[i][3:]); i+=1
            blocks.append('<div class="foot">'+'<br>'.join(parts)+'</div>'); continue
        cur.append(ln); i+=1
    flush()

    html_blocks=[]
    for b in blocks:
        if b.startswith('# '):
            t=b[2:].split('\n')
            title=t[0].strip(); rest=[x[2:].strip() for x in t[1:] if x.startswith('>')]
            series=rest[0] if rest else ''; sub=rest[1] if len(rest)>1 else ''
            h=f'<div class="top">\n<div class="series">{series}</div>\n<h1>{title}</h1>\n'
            if sub: h+=f'<div class="sub">{sub}</div>\n'
            html_blocks.append(h+'</div>')
        elif b.startswith('@sutra '):
            lab,body=b[7:].split('｜',1)
            html_blocks.append(f'<div class="sutra"><span class="n">{lab}</span>{body}</div>')
        elif b.startswith('@q '):
            lab,body=b[3:].split('｜',1)
            html_blocks.append(f'<div class="q"><span class="n">{lab}</span>{body}</div>')
        elif b.startswith('## '):
            lb,h2=(b[3:].split(' § ',1)+[''])[:2]
            html_blocks.append(f'<div class="sec"><div class="lb">{lb}</div><h2>{h2}</h2></div>' if h2
                               else f'<div class="sec"><div class="lb">{lb}</div></div>')
        elif b.startswith('### '):
            html_blocks.append(f'<h3>{b[4:].strip()}</h3>')
        elif b.startswith('!fig '):
            m=re.match(r'!fig #(\w+) ⟪(.*)⟫ (.*)', b)
            h,alt,cap=m.group(1),m.group(2),m.group(3)
            html_blocks.append(fig_by_hash(h, assets, alt, cap))
        elif b.startswith('@html '):
            html_blocks.append(b[6:])
        else:
            html_blocks.append(f'<p>{b}</p>')
    body='\n\n'.join(html_blocks)
    return head+'<div class="page">\n\n'+body+'\n\n</div>\n</body>\n</html>\n'

def main():
    root=pathlib.Path(__file__).resolve().parent.parent
    assets=root/'book/md'
    check='--check' in sys.argv
    diffs=[]
    for line in (root/'scripts/manifest.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip(): continue
        juan,title,fn=line.split('|'); slug=fn[:-5]
        md=(root/'book/md'/f'{slug}.md').read_text(encoding='utf-8')
        head=(root/'book/md/_head'/f'{slug}.html').read_text(encoding='utf-8')
        out=build(md, head, assets, slug)
        target=root/'book/src'/fn
        old=target.read_text(encoding='utf-8') if target.exists() else ''
        if out!=old:
            diffs.append(slug)
            if not check: target.write_text(out,encoding='utf-8')
            else:
                # 定位首个差异行
                ol, nl = old.split('\n'), out.split('\n')
                for k in range(min(len(ol),len(nl))):
                    if ol[k]!=nl[k]:
                        print(f'  {slug} L{k+1}\n    - {ol[k][:120]}\n    + {nl[k][:120]}'); break
                else:
                    print(f'  {slug} 行数 {len(ol)} → {len(nl)}')
    print('差异章节：', diffs if diffs else '无（md 与 src 一致）')
    if check and diffs: sys.exit(1)

if __name__=='__main__': main()
