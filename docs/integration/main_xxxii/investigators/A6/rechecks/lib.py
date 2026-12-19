import json,os
OUT='/mnt/project-files/bibliotheca/work/A6/'
DB='/home/claude/scratch/A6/claims_db.json'
EDB='/home/claude/scratch/A6/edges_db.json'
def load(p):
    return json.load(open(p)) if os.path.exists(p) else []
def C(id,packet,kind,statement,repo_status,audited,agrees,commit,path,line=None,pr=None,branch='main',disagree='',domain='pi/BBP base-16 normality',definitions=None,hyp=None,quant='',proof='',strongest='',depends=None,tests=None,receipts=None,rechecked=False,recheck='',controls=None,limits='',apps='',dest='',level='read_full',notes='',lean=None):
    return dict(id=id,local_id=id.split(':',1)[1],packet=packet,kind=kind,statement=statement,domain=domain,definitions=definitions or [],hypotheses=hyp or [],quantifiers=quant,proof_summary=proof,strongest_conclusion=strongest,repo_status=repo_status,audited_status=audited,status_agrees_with_repo=agrees,status_disagreement=disagree,origin=dict(commit=commit,branch=branch,pr=pr,path=path,line=line),depends_on=depends or [],verification=dict(tests=tests or [],lean=lean or [],receipts=receipts or [],independently_rechecked=rechecked,recheck_notes=recheck),controls=controls or [],limitations=limits,applications=apps,canonical_destination=dest,examined_level=level,audit_notes=notes)
def add(claims,edges=()):
    db=load(DB); ids={c['id']:i for i,c in enumerate(db)}
    for c in claims:
        if c['id'] in ids: db[ids[c['id']]]=c
        else: db.append(c)
    json.dump(db,open(DB,'w'))
    e=load(EDB); 
    for x in edges:
        d=dict(src=x[0],dst=x[1],type=x[2],evidence=x[3],proved=x[4])
        if d not in e: e.append(d)
    json.dump(e,open(EDB,'w'))
    with open(OUT+'claims.jsonl','w') as f:
        for c in db: f.write(json.dumps(c,ensure_ascii=False)+'\n')
    with open(OUT+'edges.jsonl','w') as f:
        for d in e: f.write(json.dumps(d,ensure_ascii=False)+'\n')
    print(len(db),'claims',len(e),'edges')
