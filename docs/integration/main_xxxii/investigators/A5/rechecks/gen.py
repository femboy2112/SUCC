import json,re,sys,subprocess
sys.path.insert(0,'/home/claude/scratch/A5')
from manual import M
OUT='/mnt/project-files/bibliotheca/work/A5/'
WT='/home/claude/wt/main/'
d=json.load(open(WT+'docs/math_memory/CLAIM_CATALOG.json'))
ns_re=re.compile(r'WEIL|ZETA|HILBERT|SCHUR|TATE|SUZUKI|CONNES|MOBIUS|GAMMA|PRIME_(FORM|JET|SPHERE|CLOCK|ACTIVE)|THETA|ZENO|EULER|ADELIC|ADELES|SPECTRAL|CONTOUR|ZERO')
manual_keys={(r['packet'],r['local_id']) for r in M}
# blob-add commit per path (cache)
cache={}
def addc(p):
    if p not in cache:
        r=subprocess.run(['git','-C','/home/claude/succ','log','origin/main','--diff-filter=A','--format=%H','--',p],capture_output=True,text=True)
        cache[p]=(r.stdout.split() or [None])[-1]
    return cache[p]
def status_of(row):
    u=row.upper()
    for k,v in [('REFUTED','REFUTED'),('CONDITIONAL','CONDITIONAL'),('UNVERIFIED','UNCHECKED'),('OPEN','UNCHECKED')]:
        pass
    return 'UNCHECKED'
rows=[]
for c in d['claims']:
    ns=c['namespace']
    if not ns or not ns_re.search(ns) or re.search(r'^PI_|BBP',ns): continue
    if (c['path'],c['bare_id']) in manual_keys: continue
    raw=re.sub(r'\s+',' ',c['raw_table_row']).strip()
    cells=[x.strip() for x in raw.strip('|').split('|')]
    rs=next((x for x in cells[1:] if re.search(r'PROVED|CLASSICAL|REFUTED|OPEN|UNVERIFIED|CONDITIONAL|TESTED|OBSERVED|VERIFIED|CONJECT|IMPORT|EXTERNAL|DERIVED',x,re.I) and len(x)<200),'')
    rows.append(dict(id=f"{c['path']}:{c['bare_id']}",local_id=c['bare_id'],packet=c['path'],kind='theorem' if 'REFUTED' not in raw.upper() else 'refutation',
      statement="[catalog raw row] "+raw[:600],domain=ns,definitions=[],hypotheses=[],quantifiers="not examined",proof_summary="not examined",strongest_conclusion="not examined",
      repo_status=rs[:200],audited_status="UNCHECKED",status_agrees_with_repo=True,status_disagreement="",
      origin=dict(commit=addc(c['path']),branch="main",pr=None,path=c['path'],line=c.get('line')),depends_on=[],
      verification=dict(tests=[],lean=[],receipts=[],independently_rechecked=False,recheck_notes=""),controls=[],limitations="",applications=["RH family"],
      canonical_destination="unchanged (catalog row)",examined_level="machine_only",audit_notes="Taken from docs/math_memory/CLAIM_CATALOG.json only; status agreement means no disagreement detected, not verified."))
with open(OUT+'claims.jsonl','w') as f:
    for r in M+rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(M),len(rows))
E=[]
def e(s,dd,t,ev,p): E.append(dict(src=s,dst=dd,type=t,evidence=ev,proved=p))
A='research/2026-12-14/'
e("principia_acuum:PA-02","principia_acuum:PA-01","requires",A+"principia_acuum/THEOREMS.md:21",True)
e("principia_acuum:PA-03","principia_acuum:PA-02","requires",A+"principia_acuum/THEOREMS.md:60",True)
e("principia_acuum:PA-03","principia_circuitus:CI-07","generalizes",A+"principia_acuum/THEOREMS.md:82",True)
e("principia_acuum:PA-04","principia_acuum:PA-03","requires",A+"principia_acuum/THEOREMS.md:96",True)
e("principia_acuum:PA-04","docs:CW-20","equivalent_to","both are Weil's criterion (Bombieri 2000 Thm 2)",True)
e("principia_acuum:PA-05","principia_acuum:PA-04","specializes","Schur complement refinement of K_m PSD",True)
e("principia_acuum:PA-REF","principia_acuum:PA-05","requires","synthetic pair receipt",True)
e("principia_acuum:PA-REF","principia_nummi:NM-07","requires",A+"principia_acuum/CLAIMS.md:10",True)
e("principia_acuum:PA-06","principia_memoriae:MM-09","equivalent_to",A+"principia_acuum/THEOREMS.md:136 (both equivalent to RH)",True)
e("principia_chebyshevi:CH-03","principia_acuum:PA-02","requires",A+"principia_chebyshevi/THEOREMS.md:46",True)
e("principia_chebyshevi:CH-05","principia_chebyshevi:CH-04","requires",A+"principia_chebyshevi/THEOREMS.md:90",True)
e("principia_chebyshevi:CH-05","principia_acuum:PA-04","equivalent_to","both RH-equivalent",True)
e("principia_chebyshevi:CH-06","principia_chebyshevi:CH-05","requires",A+"principia_chebyshevi/THEOREMS.md:121",True)
e("principia_chebyshevi:CH-07","principia_chebyshevi:CH-06","requires",A+"principia_chebyshevi/THEOREMS.md:162",True)
e("principia_chebyshevi:CH-08","principia_chebyshevi:CH-06","supplies_bound_for",A+"principia_chebyshevi/THEOREMS.md:208",True)
e("principia_chebyshevi:CH-OPEN","principia_chebyshevi:CH-07","requires","open target is the CH-07 remainder",False)
e("principia_perventionis:PV-02","principia_perventionis:PV-01","requires",A+"principia_perventionis/THEOREMS.md:25",True)
e("principia_perventionis:PV-04","principia_perventionis:PV-03","requires",A+"principia_perventionis/THEOREMS.md:50",True)
e("principia_perventionis:PV-05","principia_perventionis:PV-04","requires",A+"principia_perventionis/THEOREMS.md:72",True)
e("principia_perventionis:PV-06","principia_perventionis:PV-05","requires",A+"principia_perventionis/THEOREMS.md:98",True)
e("principia_perventionis:PV-11","principia_perventionis:PV-06","requires",A+"principia_perventionis/THEOREMS.md:182",True)
e("principia_perventionis:PV-10","principia_perventionis:PV-04","requires",A+"principia_perventionis/THEOREMS.md:174",True)
e("principia_perventionis:PV-03","principia_acuum:PA-04","equivalent_to","both RH-equivalent (Báez-Duarte vs Weil)",True)
e("principia_unitatis_cucc:UZ-1","principia_circuitus:CI-07","requires","BBP_AND_WEIL.md §L uses CI-07 normalization",True)
e("principia_unitatis_cucc:UZ-2","principia_unitatis_cucc:UZ-1","requires","BBP_AND_WEIL.md §L",True)
e("principia_quadraturae:ND-02","principia_acuum:PA-04","equivalent_to","both RH-equivalent",True)
e("docs:FSW-03","docs:CW-20","equivalent_to","both RH-equivalent",True)
e("docs:CFS-04","docs:WB4-12","requires","WB4 high-sector coercivity",True)
e("docs:PDQ-08","docs:WB4-12","requires","pinned signed-Weil budget",True)
e("docs:AMW-06B","docs:WB4-12","suggests_connection","WB4-12 supersedes in constant/codimension",True)
e("docs:WB4-12","docs:CW-05","requires","original completed Weil source",True)
e("docs:RH_HANDOFF-EXT","docs:CW-20","proves","external Lean proof (reported, not replayed)",False)
with open(OUT+'edges.jsonl','w') as f:
    for x in E: f.write(json.dumps(x)+'\n')
print(len(E))
