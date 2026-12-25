"""Replay exact local charts, actual Gamma events, finite mixed addresses, and decoder."""
import gzip
import hashlib
import json
from pathlib import Path
import reciprocity as R

def encoded(x):
    return json.dumps(R.V.S.serial(x),sort_keys=True,separators=(",",":")).encode()

def digest(x):return hashlib.sha256(encoded(x)).hexdigest()

def run():
    roots=[(n,R.root(n)) for n in range(1,13)]
    chart=[R.chart_census(c,n,h) for c in range(3) for n in (2,4) for h in (1,3)]
    rows=[]
    for j,edges in ((20,17),(35,30),(60,54),(80,68),(100,86),(160,125)):
        x=R.refined_row(0,1,j,0,edges)
        rows.append(dict(j=j,J=x["J"],edges=edges,e=x["ternary"]["e"],old=x["old"]["status"],
                         new=x["new"]["status"],certified=x["new"].get("uniform_gap_certified"),
                         full_sha256=digest(x)))
    scan=[R.force_chart(j) for j in range(729)]
    events=[]
    for kind,depth in (("integral",0),("integral",1),("pole",4),("pole",5),("pole",6)):
        q,classes=R.event_classes(kind,depth)
        hits=[x["J"] for x in scan if (x["valuation"]>=depth if kind=="integral" else x["valuation"]<=-depth)]
        assert hits==[j for j in range(729) if j%q in classes]
        events.append(dict(kind=kind,depth=depth,period=q,classes=classes,hits=hits))
    births=[R.birth(a) for a in range(1,7)]
    return dict(roots=roots,charts=chart,force_scan_sha256=digest(scan),force_events=events,
                force_examples=[R.force_chart(j) for j in (0,1,2,7,23,31)],
                mixed=[R.mixed_census(3,3),R.mixed_census(4,2)],
                native_mixed=[R.native_mixed_audit(j,5,5) for j in (9,10,11,60)],
                joint=[R.joint_events(100,1500,1,3,2,"integral",0),
                       R.joint_events(100,1500,2,3,2,"pole",4)],
                geometric=[R.geometric_check(n,m) for n,m in ((1,0),(8,2),(30,3),(64,16))],
                births=births,record_pair=[R.phase_depth(60,0,1,64,i) for i in range(60,64)],
                memory=R.finite_memory(20,4),refined=rows,full_small_refined=R.refined_row(0,1,20,0,17),
                norm_counts=R.norm_counts(100),zeta=R.zeta_packet(60,2),
                wrong_fibers=[R.refined_fiber_control(0,1,j) for j in (20,60,100)])

def payload():return encoded(run())

if __name__=="__main__":
    Path(__file__).with_name("receipt.json.gz").write_bytes(gzip.compress(payload(),mtime=0))
    for x in run()["refined"]:print(x["j"],x["edges"],x["old"],x["new"],x["e"])
