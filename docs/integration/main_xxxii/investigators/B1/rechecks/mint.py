import re,json,subprocess,collections,sys
REPO='/home/claude/succ'
IDENT=r"([A-Z][A-Z0-9]*(?:-[A-Z][A-Z0-9]*)*)-([0-9]{1,4}[a-zA-Z]?)"
ROW=re.compile(r"^\|\s*\[?(?:\*\*|`)?(?:(?:Theorem|Proposition|Lemma|Claim|Corollary|Definition)\s+)?"+IDENT+r"\b")
LAB=re.compile(r"^(?:#{1,6}\s+|\*\*|`|[-*] +\*\*)(?:(?:Theorem|Proposition|Lemma|Claim|Corollary|Definition|Conjecture)\s+)?"+IDENT+r"\b")
STOP={'SHA','UTF','ISO','RFC','PR','CI','UTC','HTTP','LEAN','GPT','TLS','T','X','Q','P','N','L','S','E','C','R','K','M','A','B','D','F','G','H','I','J','O','U','V','W','Y','Z'}
def git(*a): return subprocess.check_output(['git',*a],cwd=REPO).decode('utf-8','replace')
def scan_text(txt):
    out=collections.defaultdict(set)
    fence=False
    for n,line in enumerate(txt.splitlines(),1):
        s=line.strip()
        if s.startswith('```') or s.startswith('~~~'): fence=not fence; continue
        if fence: continue
        m=ROW.match(s) or LAB.match(s)
        if m and m.group(1) not in STOP and not m.group(1).startswith('MM-'):
            out[m.group(1)].add((m.group(1)+'-'+m.group(2),n))
    return out
def scan_commit(rev,paths):
    res={}
    for p in paths:
        if not p.endswith('.md'): continue
        try: txt=git('show',f'{rev}:{p}')
        except subprocess.CalledProcessError: continue
        r=scan_text(txt)
        if r: res[p]={k:sorted(v,key=lambda x:x[1]) for k,v in r.items()}
    return res
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='main':
        paths=git('ls-tree','-r','--name-only','58fc90ef','--','research','docs/CLAIM_SUPPLEMENT_*','docs/principia','handoffs').split('\n')
        paths=[p for p in paths if p.endswith('.md') and '/historical/' not in p and 'source_variants' not in p]
        res=scan_commit('58fc90ef',paths)
        pref=collections.defaultdict(set)
        for p,d in res.items():
            pk='/'.join(p.split('/')[:3]) if p.startswith('research/') else p
            for k in d: pref[k].add(pk)
        json.dump({k:sorted(v) for k,v in pref.items()},open('/home/claude/scratch/B1/main_prefixes.json','w'),indent=0)
        print(len(pref),'prefixes on main across',len(res),'files')
    else:
        rev,base=sys.argv[2],sys.argv[3]
        paths=git('diff','--name-only','--diff-filter=AM',base,rev).split('\n')
        res=scan_commit(rev,paths)
        json.dump(res,open(f'/home/claude/scratch/B1/mint_{mode}.json','w'),indent=0)
        pref=collections.defaultdict(set)
        for p,d in res.items():
            for k,v in d.items(): pref[k].add('/'.join(p.split('/')[:3]))
        print(mode,len(res),'files',len(pref),'prefixes')
