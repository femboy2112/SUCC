"""Generate deterministic receipts from isolated copies; parent validation follows."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[3]
MODULE=ROOT/'observational_succ/talisman_ternary_intertextion.py'
def isolated(x,horizon,rows):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'constructor.py';p.write_bytes(MODULE.read_bytes())
        data=dict(x=x,max_clock=horizon,max_nodes=5000,ternary_rows=rows,L=8)
        run=subprocess.run([sys.executable,'-I','-S',str(p)],cwd=d,text=True,input=json.dumps(data),
                           capture_output=True,check=True)
        return json.loads(run.stdout)
def summarize(r):
    C=r['chain'];a=r['attempts'];return dict(
        origin=r['origin'],status=r['status'],
        bidegree=[C['n'],C['A']] if C else None,word=C['word'] if C else None,
        candidates=len(a),nodes=sum(v['nodes'] for v in a),
        max_nodes=max((v['nodes'] for v in a),default=0),
        absent=sum(v['status']=='ABSENT' for v in a),
        unresolved=sum(v['status']=='UNRESOLVED' for v in a),
        join=a[-1]['join'] if a and C else None)
if len(sys.argv)>1:
    x=int(sys.argv[1]);r=isolated(x,70 if x==871 else 45,4)
    section=sys.argv[2] if len(sys.argv)>2 else 'all'
    if section=='states':r=r['unfold']
    elif section=='chain':r={k:v for k,v in r.items() if k!='unfold'}
    print(json.dumps(r,sort_keys=True,separators=(',',':')))
else:
    cohort=[summarize(isolated(x,45,4)) for x in range(1,64,2)]
    compare=[]
    for x in (27,31,41,97,871):
        cap=70 if x==871 else 45
        compare.append(dict(origin=x,cap=cap,pure=summarize(isolated(x,cap,None)),
                            coupled=summarize(isolated(x,cap,4))))
    print(json.dumps(dict(bounds=dict(node_cap_per_candidate=5000,window=8,ternary_rows=4),
                          cohort=cohort,compare=compare),sort_keys=True,separators=(',',':')))
