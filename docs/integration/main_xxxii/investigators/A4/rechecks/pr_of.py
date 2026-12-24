import json,subprocess,sys,datetime
prs=json.load(open('/mnt/project-files/bibliotheca/raw/prs.json'))
G='/home/claude/succ'
def anc(a,b):
    return subprocess.run(['git','-C',G,'merge-base','--is-ancestor',a,b],capture_output=True).returncode==0
def date(c):
    return subprocess.run(['git','-C',G,'log','-1','--format=%cI',c],capture_output=True,text=True).stdout.strip()[:10]
for c in sys.argv[1:]:
    d=datetime.date.fromisoformat(date(c))
    cands=[]
    for p in sorted(prs,key=lambda p:p['n']):
        pd=datetime.date.fromisoformat(p['created'][:10])
        if abs((pd-d).days)>6 or not p.get('sha'): continue
        if anc(c,p['sha']):
            cands.append(p["n"]); break
    # originating = smallest PR whose head contains c and whose base head doesn't
    print(c, d, cands[:6])
