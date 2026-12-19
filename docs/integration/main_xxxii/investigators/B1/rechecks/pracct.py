import json,csv,re,collections,glob,os,sys
W='/home/claude/scratch/B1/wt_main/docs/'
prs=json.load(open('/mnt/project-files/bibliotheca/raw/prs.json'))
P={p['n']:p for p in prs}
main=set(open('/home/claude/scratch/B1/main_commits.txt').read().split())
rec=collections.defaultdict(list)   # pr -> [(source, disposition, head)]
def add(n,src,disp,head):
    try: n=int(n)
    except: return
    rec[n].append({'source':src,'disposition':disp,'head':head})
def tsv(path):
    return list(csv.DictReader(open(W+path,encoding='utf-8'),delimiter='\t'))
for r in tsv('integration/main_xxix/PR_DISPOSITIONS.tsv'): add(r['number'],'docs/integration/main_xxix/PR_DISPOSITIONS.tsv',r['disposition'],r['tip'])
for r in tsv('integration/main_xxviii/PR_DISPOSITIONS.tsv'): add(r['number'],'docs/integration/main_xxviii/PR_DISPOSITIONS.tsv',r['disposition'],r['head'])
for r in tsv('integration/main_xxx/PR_DISPOSITIONS.tsv'): add(r['number'],'docs/integration/main_xxx/PR_DISPOSITIONS.tsv',r['disposition'],r['tip'])
for r in tsv('integration/main_xxxi/PR_DISPOSITIONS.tsv'): add(r['pr'],'docs/integration/main_xxxi/PR_DISPOSITIONS.tsv',r['disposition'],r['head'])
d=json.load(open(W+'integration/main_xxvii/pr_dispositions.json'))
for p in d['pull_requests']: add(p['number'],'docs/integration/main_xxvii/pr_dispositions.json',p.get('status'),p['head']['sha'])
d=json.load(open(W+'ACADEMIC_PR_COVERAGE_MANIFEST_2026-10-15.json'))
for p in d['prs']: add(p['pr'],'docs/ACADEMIC_PR_COVERAGE_MANIFEST_2026-10-15.json',p['disposition'],p['head'])
for line in open(W+'MAIN_XXVI_PR_DISPOSITIONS.md',encoding='utf-8'):
    m=re.match(r'\|\s*\[#(\d+)\][^|]*\|\s*`([0-9a-f]+)`\s*\|[^|]*\|[^|]*\|\s*([^|]+?)\s*\|',line)
    if m: add(m.group(1),'docs/MAIN_XXVI_PR_DISPOSITIONS.md',m.group(3),m.group(2))
# branch archive: map branch->pr by head ref name
d=json.load(open(W+'BRANCH_ARCHIVE_MANIFEST_2026-10-14.json'))
byhead=collections.defaultdict(list)
for p in prs: byhead[p['head']].append(p['n'])
for b,v in d['branches'].items():
    for n in byhead.get(b,[]): add(n,'docs/BRANCH_ARCHIVE_MANIFEST_2026-10-14.json',v['disposition']+'/'+v['manifest_category'],v['tip'])
# integration manifests: any dict with int 'pr' and 'head'
def walk(x,src):
    if isinstance(x,dict):
        if isinstance(x.get('pr'),int) and isinstance(x.get('head'),str):
            add(x['pr'],src,x.get('disposition'),x['head'])
        for v in x.values(): walk(v,src)
    elif isinstance(x,list):
        for v in x: walk(v,src)
for f in sorted(glob.glob(W+'SUCC_*_MANIFEST_*.json')+glob.glob(W+'SUCC_ACADEMIC_*_MERGE_COVERAGE.json')):
    walk(json.load(open(f)),f.replace('/home/claude/scratch/B1/wt_main/',''))
out={}; stats=collections.Counter(); headmis=[]
for n,p in sorted(P.items()):
    srcs=rec.get(n,[])
    dedup={}
    for s in srcs: dedup.setdefault(s['source'],s)
    srcs=list(dedup.values())
    mism=[s for s in srcs if s['head'] and not p['sha'].startswith(s['head'][:12].lower()) and not s['head'].startswith('research/')]
    for s in mism: headmis.append({'pr':n,'source':s['source'],'recorded_head':s['head'],'github_head':p['sha']})
    out[str(n)]={'state':'merged' if p['merged'] else p['state']+('_unmerged' if p['state']=='closed' else ''),
        'head':p['sha'],'head_ref':p['head'],'base':p['base'],'reachable_from_main':p['sha'] in main,
        'disposition_source':[s['source'] for s in srcs],'dispositions':sorted({str(s['disposition']) for s in srcs}),
        'recorded_head_mismatch':[s['source'] for s in mism]}
    stats[(out[str(n)]['state'], bool(srcs))]+=1
nodisp=[n for n,v in out.items() if not v['disposition_source']]
json.dump({'universe':{'main':'58fc90ef24ef75d0dd070b023979db06a1524b5d','prs':len(P)},'prs':out},open('/mnt/project-files/bibliotheca/work/B1/pr_accounting.json','w'),indent=1)
print(stats); print('no disposition:',len(nodisp),nodisp)
print('head mismatches',len(headmis)); print(collections.Counter(h['source'] for h in headmis))
json.dump(headmis,open('/home/claude/scratch/B1/headmis.json','w'),indent=1)
srcc=collections.Counter(s for v in out.values() for s in v['disposition_source']); print(srcc)
import subprocess
acc=json.load(open('/mnt/project-files/bibliotheca/work/B1/pr_accounting.json'))
for n in nodisp:
    r=subprocess.run(['grep','-rlE',r'(#|pull/)'+n+r'\b','docs','README.md'],cwd='/home/claude/scratch/B1/wt_main',capture_output=True,text=True)
    acc['prs'][n]['mentioned_in_main_docs']=sorted(r.stdout.split())[:20]
for h in headmis:
    acc['prs'][str(h['pr'])].setdefault('recorded_head_notes',[]).append(f"{h['source']} records {h['recorded_head'][:12]}, an ancestor of final GitHub head (PR gained commits after that snapshot)")
acc['summary']={'no_structured_disposition':nodisp,'head_mismatches':headmis,
 'note':'disposition_source lists documents in main 58fc90ef whose structured rows name this PR. reachable_from_main computed against git rev-list 58fc90ef. PR #465 has no refs/pull/465/head in the clone (also recorded as missing_advertised_pr_heads in docs/integration/main_xxvii/pr_dispositions.json); its head 70f4146d is nevertheless reachable from main.'}
json.dump(acc,open('/mnt/project-files/bibliotheca/work/B1/pr_accounting.json','w'),indent=1)
