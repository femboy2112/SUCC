from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from horologium import *

def literal(x,limit=1000):
    states=[x];w=[]
    while x!=1 and len(w)<limit:
        a=0;t=3*x+1
        while t%2==0:t//=2;a+=1
        x=t;states.append(x);w.append(a)
    return states,tuple(w),x==1

def run():
    chains=edges=clockchecks=monoid=0
    records=[];keys={};clocks={}
    for x in range(1,1002,2):
        states,w,root=literal(x);assert root
        c=clock(w);key=ground_key(x);chain=ground_chain(x)
        assert x in chain and ground_project(x)==chain[-1]
        assert ground_project(chain[-1])==chain[-1]
        for y,z in zip(chain,chain[1:]):
            assert actual_step(y)==(2,z) and ground_key(y)==key;edges+=1
        assert all(ground_key(y)==key for y in chain)
        if x!=1:
            a,z=actual_step(x);cz=clock(literal(z)[1]);assert c==letter(a)+cz
            if a==2:
                assert (c.M,c.D)==(cz.M,cz.D) and key==ground_key(z)
                assert quotient_step(x)==quotient_step(z)
            t=chain[-1];q=quotient_step(x)
            assert q["terminal"]==t and q["a"]!=2 and q["next_terminal"]==ground_project(q["arrival"])
        if key in keys:assert chain==keys[key]
        keys[key]=chain;chains+=1;clockchecks+=len(w)
        if x in (1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,37,41,77,81,109,149):
            records.append(dict(x=x,a=w[0] if w else None,y=states[1] if w else None,
                                **c.row(),key=key,ground_chain=chain))
        clocks[x]=(c,key,w)
    # Clock quotient is strictly coarser than the exact ground equivalence.
    c15,k15,w15=clocks[15];c19,k19,w19=clocks[19]
    assert (c15.M,c15.D)==(c19.M,c19.D) and k15!=k19
    c77,k77,w77=clocks[77];c81,k81,w81=clocks[81]
    assert c77==c81 and w77!=w81 and k77!=k81
    s77,s81=Signal.word(w77),Signal.word(w81)
    assert s77.C!=s81.C
    for G in range(4):
        for M in range(5):
            for D in range(-6,17):
                w=realize_clock(G,M,D)
                expected=(D==0) if M==0 else (D>=-M and D!=-M+1)
                assert (w is not None)==expected
                if w is not None:
                    s=Signal.word(w);U,W=s.canonical();x=2*U+1+2*s.P
                    assert literal(x,len(w))[1]==w
                monoid+=1
    traces=[gamma_trace(x,n) for x,n in ((1,1),(9,10),(27,60),(77,10),(81,10),(41,10),(37,10),(109,10),(11,10),(9,1),(9,2))]
    lanes=[v for row in traces for v in row["raw"]]
    epoch,turns=paid_ternary(lanes+[0,9],2);assert turns[-1][2]==turns[-2][2]=="0"
    scan=suffix_scan(1000001);hits=scan["rows"]
    assert [row["y"] for row in hits]==[3,7,41]
    assert [r["y"] for r in hits if r["raw_mismatch"]]==[41]
    assert [r["y"] for r in hits if r["matched_binary"]]==[7]
    assert [r["y"] for r in hits if r["matched_shear"]]==[7]
    fibers=[frame_fiber(y,100) for y in (7,41,1)]
    for F in fibers:
        for r,t in zip(F,F[1:]):
            assert t["x"]==4*r["x"]+1
            assert t["clock"]["H"]==r["clock"]["H"] and t["clock"]["V"]==r["clock"]["V"]+2
            assert t["clock"]["M"]-r["clock"]["M"]==int(r["a"]==2)
            assert t["suffix"]==r["suffix"]
    scans={k:[] for k in ("raw_mismatch","matched_binary","matched_shear","normalized_binary")}
    for x in range(3,10002,2):
        _,y=fast_step(x)
        if y==1:continue
        _,w,root=literal(x,y+1)
        if not root:continue
        c=clock(w)
        for k in scans:
            if frame_source(x,c,k):scans[k].append(x)
    assert scans==dict(raw_mismatch=[27,109,437,1749,6997],matched_binary=[9],matched_shear=[9],normalized_binary=[9,37,149,597,2389,9557])
    return dict(status="PASS: exact ground clock covariance and index fibers",chains=chains,ground_edges=edges,
                clock_checks=clockchecks,monoid_checks=monoid,table=records,suffix_scan=scan,
                fibers=fibers,direct_scan=scans,traces=traces,paid_epoch=epoch,turns=turns,
                quotient_collision=[dict(x=15,clock=c15.row(),key=k15,w=w15),dict(x=19,clock=c19.row(),key=k19,w=w19)],
                full_clock_collision=[dict(x=77,clock=c77.row(),key=k77,w=w77,C=s77.C),dict(x=81,clock=c81.row(),key=k81,w=w81,C=s81.C)])
if __name__=="__main__":print(json.dumps(run(),separators=(",",":")))
