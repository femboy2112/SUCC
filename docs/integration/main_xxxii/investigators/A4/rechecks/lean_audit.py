import re,os,glob,json,sys
root='/home/claude/wt/main'
os.chdir(root)
wf={p:open(p).read() for p in glob.glob('.github/workflows/*.yml')}
scripts={p:open(p,errors='ignore').read() for p in glob.glob('scripts/**/*.py',recursive=True)+glob.glob('scripts/**/*.sh',recursive=True)}
rows=[]
def strip_comments(s):
    s=re.sub(r'/-.*?-/','',s,flags=re.S)
    s=re.sub(r'--[^\n]*','',s)
    return s
for f in sorted(glob.glob('formal/**/*.lean',recursive=True)):
    raw=open(f).read(); code=strip_comments(raw)
    base=os.path.basename(f); stem=base[:-5]
    refs=[w for w,t in wf.items() if f in t or base in t or ('formal/EODCS_*.lean' in t and base.startswith('EODCS_')) or ('formal/LonelyRunner*.lean' in t and base.startswith('LonelyRunner')) or (os.path.dirname(f)+'/**' in t)]
    srefs=[s for s,t in scripts.items() if base in t or f in t]
    # scripts referenced by workflows
    wref2=[w for w,t in wf.items() for s in srefs if os.path.basename(s) in t]
    d=dict(path=f,lines=raw.count('\n'),
      sorry=len(re.findall(r'\bsorry\b',code)),admit=len(re.findall(r'\badmit\b',code)),
      axiom=len(re.findall(r'^\s*(private\s+)?axiom\s',code,flags=re.M)),
      native_decide=len(re.findall(r'native_decide',code)),
      opaque=len(re.findall(r'^\s*opaque\s',code,flags=re.M)),
      mathlib='import Mathlib' in code,
      theorems=len(re.findall(r'^\s*(private\s+|protected\s+)?(theorem|lemma)\s',code,flags=re.M)),
      workflows=sorted(set([os.path.basename(x) for x in refs+wref2])))
    rows.append(d)
json.dump(rows,open('/home/claude/scratch/A4/lean_audit.json','w'),indent=1)
tot=lambda k: sum(r[k] for r in rows)
print(len(rows),'files; theorems',tot('theorems'),'sorry',tot('sorry'),'admit',tot('admit'),'axiom',tot('axiom'),'native_decide',tot('native_decide'),'opaque',tot('opaque'),'mathlib files',sum(r['mathlib'] for r in rows))
print('no CI workflow:',[r['path'] for r in rows if not r['workflows']])
for r in rows:
    if r['sorry'] or r['admit'] or r['axiom'] or r['native_decide'] or r['opaque']: print(r['path'],{k:r[k] for k in ['sorry','admit','axiom','native_decide','opaque']},r['workflows'])
