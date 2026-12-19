import json,glob,os,importlib.util,sys
SHA={959:'7f19a6e2cc',960:'c816f48b1e',961:'3dff9b5d9a',962:'66e7f94371',963:'903d8468c8',964:'26cf42e162',965:'6b8f550696',966:'0dbc701b57',967:'c0c758cc69',968:'06382e6cdc',969:'9d96cf308b',970:'f7020038d4',971:'377ae4dc80',972:'29c653a0ca',973:'c5085e61ec'}
OUT='/mnt/project-files/bibliotheca/work/A3/'
claims=[];edges=[]
for f in sorted(glob.glob('/home/claude/scratch/A3/claims/p*.py')):
    spec=importlib.util.spec_from_file_location(os.path.basename(f)[:-3],f);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    pk='research/2026-12-17/'+m.PACKET; slug=m.PACKET
    for c in m.CLAIMS:
        lid=c['local_id']
        rec={"id":f"{slug}:{lid}","local_id":lid,"packet":pk,"kind":c.get('kind','theorem'),
             "statement":c['statement'],"domain":c.get('domain',''),"definitions":c.get('definitions',[]),
             "hypotheses":c.get('hypotheses',[]),"quantifiers":c.get('quantifiers',''),
             "proof_summary":c.get('proof',''),"strongest_conclusion":c.get('strongest',''),
             "repo_status":c.get('repo_status',''),"audited_status":c['audited'],
             "status_agrees_with_repo":c.get('agrees',True),"status_disagreement":c.get('disagree',''),
             "origin":{"commit":SHA[m.PR],"branch":f"PR#{m.PR} head","pr":m.PR,"path":pk+'/'+c.get('file','MANUSCRIPT.md'),"line":c.get('line')},
             "depends_on":c.get('deps',[]),
             "verification":{"tests":c.get('tests',[]),"lean":[],"receipts":c.get('receipts',[]),"independently_rechecked":c.get('rechecked',False),"recheck_notes":c.get('recheck','')},
             "controls":c.get('controls',[]),"limitations":c.get('limits',''),"applications":c.get('apps',''),
             "canonical_destination":c.get('dest',getattr(m,'DEST','')),"examined_level":c.get('level','read_full'),"audit_notes":c.get('notes','')}
        claims.append(rec)
        for d in c.get('deps',[]):
            edges.append({"src":rec['id'],"dst":d,"type":"requires","evidence":c.get('dep_ev',pk+'/MANUSCRIPT.md'),"proved":c.get('dep_proved',True)})
    for e in getattr(m,'EDGES',[]):
        edges.append(e)
ids=[c['id'] for c in claims]
dup=[i for i in set(ids) if ids.count(i)>1]
open(OUT+'claims.jsonl','w').write(''.join(json.dumps(c,ensure_ascii=False)+'\n' for c in claims))
open(OUT+'edges.jsonl','w').write(''.join(json.dumps(e,ensure_ascii=False)+'\n' for e in edges))
print(len(claims),'claims',len(edges),'edges','dups',dup)
