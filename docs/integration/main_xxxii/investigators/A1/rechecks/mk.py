# helper: per-packet claim modules define PACKET, COMMIT, PR, BRANCH, PATHBASE and list CL of dicts, EDGES list
import json
KEYS=["id","local_id","packet","kind","statement","domain","definitions","hypotheses","quantifiers","proof_summary","strongest_conclusion","repo_status","audited_status","status_agrees_with_repo","status_disagreement","origin","depends_on","verification","controls","limitations","applications","canonical_destination","examined_level","audit_notes"]
def build(mod):
    out=[]
    for c in mod.CL:
        d={}
        slug=mod.SLUG
        d["id"]=f"{slug}:{c['lid']}"; d["local_id"]=c['lid']; d["packet"]=mod.PACKET
        d["kind"]=c['kind']; d["statement"]=c['st']; d["domain"]=c.get('dom',mod.DOM)
        d["definitions"]=c.get('defs',[]); d["hypotheses"]=c.get('hyp',[]); d["quantifiers"]=c.get('q','')
        d["proof_summary"]=c.get('pf',''); d["strongest_conclusion"]=c.get('sc',c['st'][:300])
        d["repo_status"]=c['rs']; d["audited_status"]=c['as']; agree=c.get('agree',True)
        d["status_agrees_with_repo"]=agree; d["status_disagreement"]=c.get('dis','')
        d["origin"]={"commit":c.get('commit',mod.COMMIT),"branch":c.get('branch',mod.BRANCH),"pr":c.get('pr',mod.PR),"path":c.get('path',mod.PATH),"line":c.get('line')}
        d["depends_on"]=c.get('dep',[])
        d["verification"]={"tests":c.get('tests',getattr(mod,'TESTS',[])),"lean":c.get('lean',[]),"receipts":c.get('rec',getattr(mod,'RECEIPTS',[])),"independently_rechecked":c.get('rck',False),"recheck_notes":c.get('rn','')}
        d["controls"]=c.get('ctl',[]); d["limitations"]=c.get('lim',''); d["applications"]=c.get('app','')
        d["canonical_destination"]=c.get('dest',getattr(mod,'DEST','')); d["examined_level"]=c.get('lvl','read_full'); d["audit_notes"]=c.get('note','')
        out.append(d)
    return out
if __name__=='__main__':
    import importlib,sys,os,glob
    sys.path.insert(0,'/home/claude/scratch/A1/claims')
    allc=[];alle=[];ids=set()
    for f in sorted(glob.glob('/home/claude/scratch/A1/claims/p_*.py')):
        m=importlib.import_module(os.path.basename(f)[:-3])
        cs=build(m)
        for c in cs:
            assert c['id'] not in ids, c['id']; ids.add(c['id'])
            assert c['audited_status'] in "CLASSICAL|IMPORTED|ORIGINAL_PROVED|REDISCOVERY|NEW_COMBINATION|EXACT_FINITE_CERTIFICATE|COMPUTATIONAL_OBSERVATION|CONDITIONAL|CONJECTURE|PROPOSED_ROUTE|REFUTED|INVALID_PROOF|PHYSICAL_INTERPRETATION|UNCHECKED".split('|'),c['id']
            assert c['kind'] in "definition|axiom|theorem|lemma|corollary|identity|construction|algorithm|conjecture|counterexample|certificate|obligation|no_go|refutation".split('|'),c['id']
        allc+=cs
        for e in getattr(m,'EDGES',[]):
            src,dst,typ,ev,pr=e
            assert typ in "requires|proves|generalizes|specializes|equivalent_to|transports_to|supplies_bound_for|contradicts|supersedes|implements|verifies|suggests_connection".split('|')
            alle.append({"src":src,"dst":dst,"type":typ,"evidence":ev,"proved":pr})
    W='/mnt/project-files/bibliotheca/work/A1/'
    with open(W+'claims.jsonl','w') as fh:
        for c in allc: fh.write(json.dumps(c,ensure_ascii=False)+'\n')
    with open(W+'edges.jsonl','w') as fh:
        for e in alle: fh.write(json.dumps(e,ensure_ascii=False)+'\n')
    print(len(allc),'claims',len(alle),'edges', sum(c['verification']['independently_rechecked'] for c in allc),'rechecked')
