#!/usr/bin/env python3
"""B3 wiki inventory: words, links, broken links, math balance. Read-only over the wiki clone."""
import json, os, re, sys, urllib.parse

WIKI = sys.argv[1]
MAINF = sys.argv[2]   # file list of main
MAIND = sys.argv[3]   # dir list of main
OUT = sys.argv[4]

main_files = set(open(MAINF).read().split('\n'))
main_dirs = set(open(MAIND).read().split('\n'))
pages = sorted(f for f in os.listdir(WIKI) if f.endswith('.md'))
names = {p[:-3] for p in pages}
lower = {n.lower(): n for n in names}

def norm_page(t):
    t = urllib.parse.unquote(t.strip())
    t = t.split('#')[0]
    if t.endswith('.md'):
        t = t[:-3]
    t = t.replace(' ', '-')
    return t

def strip_code(text):
    # remove fenced code blocks (but keep ```math as math, counted separately)
    text = re.sub(r'```math.*?```', ' MATHBLOCK ', text, flags=re.S)
    text = re.sub(r'```.*?```', ' ', text, flags=re.S)
    text = re.sub(r'~~~.*?~~~', ' ', text, flags=re.S)
    return text

def math_issues(text):
    issues = []
    t = strip_code(text)
    # remove $` ... `$ inline math
    t2 = re.sub(r'\$`.*?`\$', ' IM ', t, flags=re.S)
    # count $$ occurrences
    dd = t2.count('$$')
    if dd % 2:
        issues.append(f'odd $$ count ({dd})')
    t3 = re.sub(r'\$\$.*?\$\$', ' DM ', t2, flags=re.S)
    # remove inline code
    t4 = re.sub(r'`[^`\n]*`', ' ', t3)
    # escaped dollars
    t4 = t4.replace('\\$', '')
    for i, line in enumerate(t4.split('\n'), 1):
        c = line.count('$')
        if c % 2:
            issues.append(f'odd single-$ on stripped line {i}: {line.strip()[:90]}')
    bare = len(re.findall(r'(?<![`$\\])\$(?!`)[^$\n]+\$', t4))
    lp, rp = t3.count('\\('), t3.count('\\)')
    if lp != rp:
        issues.append(f'unbalanced \\( \\): {lp} vs {rp}')
    lb, rb = t3.count('\\['), t3.count('\\]')
    if lb != rb:
        issues.append(f'unbalanced \\[ \\]: {lb} vs {rb}')
    return issues, bare, len(re.findall(r'\$`', t)), dd // 2

rows = []
inbound = {n: set() for n in names}
for p in pages:
    name = p[:-3]
    text = open(os.path.join(WIKI, p), encoding='utf-8').read()
    m = re.search(r'^#\s+(.+)$', text, flags=re.M)
    title = m.group(1).strip() if m else name
    body = strip_code(text)
    words = len(re.findall(r"[A-Za-z0-9\u00c0-\u024f\u0370-\u03ff]+(?:['’-][A-Za-z]+)*", re.sub(r'\$`.*?`\$|\$\$.*?\$\$', ' ', body, flags=re.S)))
    wl_out, md_wiki_out, repo_out, ext_out, broken = set(), set(), [], [], []
    for mm in re.finditer(r'\[\[([^\]]+)\]\]', text):
        inner = mm.group(1)
        tgt = inner.split('|')[-1] if '|' in inner else inner
        tn = norm_page(tgt)
        if tn in names:
            wl_out.add(tn)
        elif tn.lower() in lower:
            wl_out.add(lower[tn.lower()])
        else:
            broken.append(('wikilink', inner))
    for mm in re.finditer(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)', text):
        url = mm.group(1)
        if url.startswith('https://github.com/femboy2112/SUCC/wiki'):
            tail = url[len('https://github.com/femboy2112/SUCC/wiki'):].lstrip('/')
            tn = norm_page(tail) if tail else 'Home'
            if tn in names: md_wiki_out.add(tn)
            elif tn.lower() in lower: md_wiki_out.add(lower[tn.lower()])
            else: broken.append(('wikiurl', url))
        elif url.startswith('https://github.com/femboy2112/SUCC/blob/') or url.startswith('https://github.com/femboy2112/SUCC/tree/'):
            rest = url.split('/', 7)
            ref = rest[6] if len(rest) > 6 else ''
            path = urllib.parse.unquote(rest[7].split('#')[0]) if len(rest) > 7 else ''
            path = path.rstrip('/')
            ok = path in main_files or path in main_dirs
            repo_out.append((ref, path, ok))
            if ref != 'main':
                broken.append(('nonmain-ref', url))
            elif not ok:
                broken.append(('repo-path-missing-in-58fc90ef', url))
        elif url.startswith('http'):
            ext_out.append(url)
        elif url.startswith('#'):
            pass
        else:
            tn = norm_page(url)
            if tn in names: md_wiki_out.add(tn)
            elif tn.lower() in lower: md_wiki_out.add(lower[tn.lower()])
            else: broken.append(('relative', url))
    outs = wl_out | md_wiki_out
    for o in outs:
        inbound[o].add(name)
    mi, bare, inl, disp = math_issues(text)
    status_words = {k: len(re.findall(k, text)) for k in ['PROVED', 'CONDITIONAL', 'OPEN', 'CONJECTURE', 'REFUTED', 'PROVED LOCAL', 'PROVED-FINITE']}
    rows.append(dict(page=name, title=title, words=words, wiki_out=sorted(outs), repo_links=len(repo_out),
                     repo_links_missing=sum(1 for r in repo_out if not r[2]), ext_links=ext_out, broken=broken,
                     math_inline=inl, math_display=disp, math_bare_dollar=bare, math_issues=mi,
                     main_xxx_refs=len(re.findall(r'Main XXX\b', text)), main_xxxi_refs=len(re.findall(r'Main XXXI', text)),
                     status_tokens=status_words))
for r in rows:
    r['inbound'] = sorted(inbound[r['page']])
json.dump(rows, open(OUT, 'w'), indent=1, ensure_ascii=False)
print('pages', len(rows), 'words', sum(r['words'] for r in rows))
print('broken total', sum(len(r['broken']) for r in rows))
print('orphans (no inbound, excl _Sidebar/_Footer)', [r['page'] for r in rows if not r['inbound']])
print('pages w/ math issues', [(r['page'], len(r['math_issues'])) for r in rows if r['math_issues']])
