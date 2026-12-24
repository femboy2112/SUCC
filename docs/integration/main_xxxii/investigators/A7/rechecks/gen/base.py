import json
SNAP="58fc90ef24ef"
CF="docs/COLLATZ_FRONTIER.md"; EF="docs/EHHS_PONTIS_FRONTIER.md"; GF="docs/GEOMETRY_FRONTIER.md"
CLAIMS=[]; EDGES=[]
def C(slug,lid,kind,statement,audited,repo_status,path,line=None,commit=SNAP,pr=None,branch="main",
      domain="positive integers / Collatz shortened map T",defs=None,hyp=None,quant="",proof="",strongest="",
      agrees=True,disagree="",deps=None,tests=None,lean=None,receipts=None,rechecked=False,notes_re="",
      controls=None,limits="",apps="",dest="",level="read_full",audit="",packet=None):
    CLAIMS.append({"id":f"{slug}:{lid}","local_id":lid,"packet":packet or path,"kind":kind,"statement":statement,
      "domain":domain,"definitions":defs or [],"hypotheses":hyp or [],"quantifiers":quant,"proof_summary":proof,
      "strongest_conclusion":strongest or statement,"repo_status":repo_status,"audited_status":audited,
      "status_agrees_with_repo":agrees,"status_disagreement":disagree,
      "origin":{"commit":commit,"branch":branch,"pr":pr,"path":path,"line":line},
      "depends_on":deps or [],"verification":{"tests":tests or [],"lean":lean or [],"receipts":receipts or [],
      "independently_rechecked":rechecked,"recheck_notes":notes_re},
      "controls":controls or [],"limitations":limits,"applications":apps,"canonical_destination":dest or path,
      "examined_level":level,"audit_notes":audit})
    return f"{slug}:{lid}"
def E(src,dst,typ,ev,proved=True):
    EDGES.append({"src":src,"dst":dst,"type":typ,"evidence":ev,"proved":proved})
