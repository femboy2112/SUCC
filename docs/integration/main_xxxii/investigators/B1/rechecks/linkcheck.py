import re,sys,json,os
from pathlib import Path
from urllib.parse import unquote
root=Path(sys.argv[1]).resolve()
targets=[root/'README.md']+sorted((root/'docs').rglob('*.md'))
LINK=re.compile(r'(?<!\!)\[(?:[^\]\[]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)')
IMG=re.compile(r'!\[[^\]]*\]\(\s*<?([^)\s>]+)>?')
REF=re.compile(r'^\s*\[[^\]]+\]:\s*(\S+)',re.M)
def anchors(p,cache={}):
    if p in cache: return cache[p]
    s=set(); counts={}
    try: txt=p.read_text(encoding='utf-8')
    except Exception: cache[p]=s; return s
    fence=False
    for line in txt.splitlines():
        if re.match(r'^\s*(```|~~~)',line): fence=not fence; continue
        if fence: continue
        m=re.match(r'^#{1,6}\s+(.*?)\s*#*\s*$',line)
        if m:
            h=m.group(1)
            h=re.sub(r'`','',h); h=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',h)
            slug=h.strip().lower()
            slug=re.sub(r'[^\w\- ]','',slug,flags=re.U).replace(' ','-')
            if slug in counts: counts[slug]+=1; slug2=f'{slug}-{counts[slug]}'
            else: counts[slug]=0; slug2=slug
            s.add(slug2)
        for a in re.findall(r'<a\s+(?:name|id)="([^"]+)"',line): s.add(a)
    cache[p]=s; return s
res={'files_checked':0,'links_checked':0,'broken_file':[],'broken_anchor':[],'external':0,'absolute_repo_urls':0}
for f in targets:
    if not f.is_file(): continue
    res['files_checked']+=1
    txt=f.read_text(encoding='utf-8',errors='replace')
    # strip fenced code and inline code
    txt2=re.sub(r'(?ms)^\s*(```|~~~).*?^\s*\1',lambda m:'\n'*m.group(0).count('\n'),txt)
    txt2=re.sub(r'`[^`\n]*`',lambda m:' '*len(m.group(0)),txt2)
    lines=txt2.split('\n')
    for ln,line in enumerate(lines,1):
        for m in list(LINK.finditer(line))+list(IMG.finditer(line)):
            u=m.group(1)
            res['links_checked']+=1
            if re.match(r'^[a-z][a-z0-9+.-]*:',u,re.I):
                res['external']+=1
                if 'github.com/femboy2112/SUCC/blob/main/' in u or 'github.com/femboy2112/SUCC/tree/main/' in u: res['absolute_repo_urls']+=1
                continue
            path,_,frag=u.partition('#')
            path=unquote(path)
            if path=='' : tgt=f
            elif path.startswith('/'): tgt=root/path.lstrip('/')
            else: tgt=(f.parent/path)
            rel=f.relative_to(root).as_posix()
            try: tgt=tgt.resolve()
            except Exception: pass
            if not tgt.exists():
                res['broken_file'].append({'src':rel,'line':ln,'link':u}); continue
            if frag and tgt.suffix=='.md' and tgt.is_file():
                fr=unquote(frag).lower()
                if fr.startswith('l') and fr[1:].split('-')[0].isdigit(): continue
                if fr not in anchors(tgt):
                    res['broken_anchor'].append({'src':rel,'line':ln,'link':u})
json.dump(res,sys.stdout,indent=1)
