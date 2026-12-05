#!/usr/bin/env python3
"""正文汉字计数（口径固定）：
剥 <style>、页头 <div class="top">、navline、<figure> 整块，再剥标签，
只数 CJK 统一汉字。图题与导航不在数内；出处（foot）计入正文——它是本书的正文层。
用法：python3 scripts/count.py [--write 台账路径]
"""
import re, sys, pathlib

CJK = re.compile(r'[\u4e00-\u9fff]')

def body_hanzi(html: str) -> int:
    s = re.sub(r'<style.*?</style>', '', html, flags=re.S)
    s = re.sub(r'<div class="top">.*?</div>\s*</div>', '', s, flags=re.S)
    s = re.sub(r'<div class="navline".*?</div>', '', s, flags=re.S)
    s = re.sub(r'<figure>.*?</figure>', '', s, flags=re.S)
    s = re.sub(r'(?s)data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+', '', s)
    s = re.sub(r'<[^>]+>', '', s)
    return len(CJK.findall(s))

def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    rows, total = [], 0
    for line in (root/'scripts/manifest.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        juan, title, fn = line.split('|')
        n = body_hanzi((root/'book/src'/fn).read_text(encoding='utf-8'))
        rows.append((juan, title, fn, n)); total += n
    out = ['| 卷 | 章 | 正文汉字 |', '| --- | --- | --- |']
    out += [f'| {j} | {t} | {n:,} |' for j, t, f, n in rows]
    out.append(f'| 合计 | {len(rows)} 章 | {total:,} |')
    text = '\n'.join(out)
    print(text)
    if '--write' in sys.argv:
        path = root/sys.argv[sys.argv.index('--write')+1]
        path.write_text('# 正文汉字台账（口径见 scripts/count.py）\n\n'+text+'\n', encoding='utf-8')
        print('written', path)

if __name__ == '__main__':
    main()
