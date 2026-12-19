import json, glob, importlib.util, os
OUT='/mnt/project-files/bibliotheca/work/A2/'
claims=[]; edges=[]
for f in sorted(glob.glob('/home/claude/scratch/A2/cl/p*.py')):
    ns={}
    exec(open(f).read(),ns)
    P=ns['PACKET']; base=ns['BASE']
    for c in ns['CLAIMS']:
        d=dict(c)
        lid=d.pop('lid')
        rec={"id":f"{ns['SLUG']}:{lid}","local_id":lid,"packet":P,
             "kind":d.pop('kind'),"statement":d.pop('st'),"domain":d.pop('dom',ns.get('DOM','')),
             "definitions":d.pop('defs',[]),"hypotheses":d.pop('hyp',[]),"quantifiers":d.pop('q',''),
             "proof_summary":d.pop('pf',''),"strongest_conclusion":d.pop('sc',''),
             "repo_status":d.pop('rs',''),"audited_status":d.pop('as_'),
             "status_agrees_with_repo":d.pop('agree',True),"status_disagreement":d.pop('dis',''),
             "origin":{"commit":ns.get("COMMIT_BY_PATH",{}).get(c.get("path",base["path"]),base["commit"]),"branch":base.get('branch',''),"pr":base['pr'],"path":d.pop('path',base['path']),"line":d.pop('line',None)},
             "depends_on":d.pop('dep',[]),
             "verification":{"tests":d.pop('tests',base.get('tests',[])),"lean":[],"receipts":d.pop('rcpt',base.get('rcpt',[])),"independently_rechecked":d.pop('rech',False),"recheck_notes":d.pop('rn','')},
             "controls":d.pop('ctl',[]),"limitations":d.pop('lim',''),"applications":d.pop('app',''),
             "canonical_destination":d.pop('dest',ns.get('DEST','')),"examined_level":d.pop('lvl','read_full'),"audit_notes":d.pop('note','')}
        assert not d, (f,lid,d)
        claims.append(rec)
    for e in ns.get('EDGES',[]):
        src,dst,t,ev,pr=e
        edges.append({"src":src,"dst":dst,"type":t,"evidence":ev,"proved":pr})
ids={c['id'] for c in claims}
assert len(ids)==len(claims), "dup ids"
with open(OUT+'claims.jsonl','w') as fh:
    for c in claims: fh.write(json.dumps(c,ensure_ascii=False)+'\n')
with open(OUT+'edges.jsonl','w') as fh:
    for e in edges: fh.write(json.dumps(e,ensure_ascii=False)+'\n')
print(len(claims),'claims',len(edges),'edges', sum(c['verification']['independently_rechecked'] for c in claims),'rechecked')
