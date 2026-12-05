#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 book/src/*.html 反抽为母本 md（book/md/<slug>.md）与样式模板（book/md/_head/<slug>.html）。
只做一次迁移；此后 md 为母本，src HTML 为产物（见 scripts/md_build.py）。"""
import re, pathlib, json
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
CJK = re.compile(r'[\u4e00-\u9fff]')
VOID = {'br','img','hr','meta','link','input'}

class Node:
    __slots__ = ('tag','attrs','kids','text')
    def __init__(s, tag=None, attrs=None, text=None):
        s.tag, s.attrs, s.kids, s.text = tag, attrs or {}, [], text or ''

class Tree(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=False)
        s.root = Node('root'); s.stack=[s.root]
    def handle_starttag(s,t,a):
        n=Node(t,dict(a)); s.stack[-1].kids.append(n)
        if t not in VOID: s.stack.append(n)
    def handle_startendtag(s,t,a):
        s.stack[-1].kids.append(Node(t,dict(a)))
    def handle_endtag(s,t):
        if t in VOID: return
        for i in range(len(s.stack)-1,0,-1):
            if s.stack[i].tag==t: del s.stack[i:]; return
    def handle_data(s,d): s.stack[-1].kids.append(Node(text=d))

def ser(n, raw=False):
    if n.tag is None: return n.text
    a=''.join(f' {k}' if v is None or v=='' else f' {k}="{v}"' for k,v in n.attrs.items())
    if n.tag in VOID: return f'<{n.tag}{a}>'
    return f'<{n.tag}{a}>'+''.join(ser(k) for k in n.kids)+f'</{n.tag}>'

def inner(n): return ''.join(ser(k) for k in n.kids)

def txt(n): return ''.join(n.text if k.tag is None else txt(k) for k in n.kids)

def find(n, tag=None, cls=None):
    out=[]
    for k in n.kids:
        if k.tag is None: continue
        if (tag is None or k.tag==tag) and (cls is None or k.attrs.get('class')==cls): out.append(k)
    return out

def blocks_of(body_div):
    return [k for k in body_div.kids if k.tag is not None]

def table_md(tbl):
    rows=[r for r in find(tbl,'tr')]
    lines=[]
    for i,r in enumerate(rows):
        cells=find(r,'th')+find(r,'td') if i==0 else find(r,'td')
        cells=[inner(c).replace('|','\\|') for c in cells]
        lines.append('| '+' | '.join(cells)+' |')
        if i==0: lines.append('|'+'|'.join([' --- ']*len(cells))+'|')
    return '\n'.join(lines)

def to_md(html, slug):
    i=html.index('<div class="page">')
    head=html[:i]
    t=Tree(); t.feed(html[i:])
    page=[n for n in t.root.kids if n.tag=='div' and n.attrs.get('class')=='page'][0]
    out=[]
    for b in blocks_of(page):
        cls=b.attrs.get('class','')
        if cls=='top':
            series=inner(find(b,'div','series')[0]) if find(b,'div','series') else ''
            h1=inner(find(b,'h1')[0]) if find(b,'h1') else ''
            sub=inner(find(b,'div','sub')[0]) if find(b,'div','sub') else ''
            out.append(f'# {h1}\n> {series}\n> {sub}' if sub else f'# {h1}\n> {series}')
        elif cls=='sutra':
            n=find(b,'span','n'); lab=inner(n[0]) if n else ''
            rest=inner(b)
            body=rest.replace(ser(n[0]),'') if n else rest
            out.append(f'@sutra {lab}｜{body}')
        elif cls=='q':
            n=find(b,'span','n'); lab=inner(n[0]) if n else ''
            rest=inner(b); body=rest.replace(ser(n[0]),'') if n else rest
            out.append(f'@q {lab}｜{body}')
        elif cls=='sec':
            lb=inner(find(b,'div','lb')[0]) if find(b,'div','lb') else ''
            h2=inner(find(b,'h2')[0]) if find(b,'h2') else ''
            out.append(f'## {lb} § {h2}' if h2 else f'## {lb}')
        elif cls=='foot':
            segs=[inner(s) for s in b.kids if s.tag=='br'] and None
            raw=inner(b)
            parts=[p.strip() for p in raw.split('<br>')]
            out.append('@foot ' + '\n@| '.join(parts))
        elif b.tag=='h3':
            out.append('### '+inner(b))
        elif b.tag=='p':
            out.append(inner(b))
        elif b.tag=='table':
            out.append(table_md(b))
        elif b.tag=='figure':
            img=find(b,'img')[0]; cap=inner(find(b,'figcaption')[0])
            src=img.attrs.get('src','') or ''
            m=re.search(r'base64,([A-Za-z0-9+/=]+)$', src)
            import hashlib, base64 as _b
            raw=_b.b64decode(m.group(1)) if m else b''
            h=hashlib.md5(raw).hexdigest()[:12] if raw else ''
            if raw:
                (ROOT/'book/md/fig').mkdir(parents=True,exist_ok=True)
                (ROOT/'book/md/fig'/f'{h}.svg').write_bytes(raw)
            alt=img.attrs.get('alt','')
            out.append(f'!fig #{h} ⟪{alt}⟫ {cap}')
        else:
            out.append('@html '+ser(b))
    return head, '\n\n'.join(out)+'\n'

def main():
    root=pathlib.Path(__file__).resolve().parent.parent
    (root/'book/md').mkdir(parents=True,exist_ok=True)
    (root/'book/md/_head').mkdir(parents=True,exist_ok=True)
    (ROOT/'book/md/fig').mkdir(parents=True,exist_ok=True)
    root=pathlib.Path(__file__).resolve().parent.parent
    idx={}
    for line in (root/'scripts/manifest.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip(): continue
        juan,title,fn=line.split('|')
        html=(root/'book/src'/fn).read_text(encoding='utf-8')
        slug=fn[:-5]
        head,md=to_md(html,slug)
        (root/'book/md'/f'{slug}.md').write_text(md,encoding='utf-8')
        (root/'book/md/_head'/f'{slug}.html').write_text(head,encoding='utf-8')
        idx[slug]=len(CJK.findall(''.join(re.findall(r'[^<>]+',md))))
        print(f'{slug}\t{idx[slug]}')
    (root/'book/md/_index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=1),encoding='utf-8')

if __name__=='__main__': main()
