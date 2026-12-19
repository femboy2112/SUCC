import json,subprocess,sys
prs=json.load(open('/mnt/project-files/bibliotheca/raw/prs.json'))
heads={}
for p in prs: heads.setdefault(p['sha'],p['n'])
def pr_for(c):
    # find PR whose head sha has c as ancestor, earliest number
    best=None
    for p in sorted(prs,key=lambda p:p['n']):
        r=subprocess.run(['git','-C','/home/claude/succ','merge-base','--is-ancestor',c,p['sha']],capture_output=True)
        if r.returncode==0: return p['n'],p['title']
    return None
for c in sys.argv[1:]:
    print(c[:12],pr_for(c))
