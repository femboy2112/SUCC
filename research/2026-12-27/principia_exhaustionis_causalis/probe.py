from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from exhaustion import *

def literal(x,n):
    w=[]
    for _ in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        w.append(a);x=y
    return tuple(w),x

def run():
    roots=[];targets=0
    for r in range(7):
        x,e=block_preimage(r,1)
        assert e==3**r
        assert x==2**(r+1)*(2**(3**r)+1)//3**(r+1)-1
        assert literal(x,r+1)==((1,)*r+(e+1,),1)
        roots.append(dict(run=r,discharge=e+1,source=str(x),bits=x.bit_length()))
        for y in range(1,32,2):
            if y%3==0:continue
            for t in (0,1):
                x,e=block_preimage(r,y,t)
                assert block(x)[:3]==(r,e,y)
                assert literal(x,r+1)==((1,)*r+(e+1,),y)
                assert e==phase_exponent(r,y)+2*3**r*t
                if r<=3 and t==0:
                    assert e==next(j for j in range(1,2*3**r+1) if (pow(2,j,3**(r+1))*y+1)%3**(r+1)==0)
                targets+=1
    for x in range(1,256,2):
        r,e,y,b=block(x)
        assert literal(x,r+1)==((1,)*r+(e+1,),y)
        assert block_preimage(r,y,(e-phase_exponent(r,y))//(2*3**r))[0]==x
    assert block(7)[:3]==(2,1,13) # macro discharge can increase height
    rails=0
    for x in range(1,128,2):
        a,y=actual_step(x);z,t=rail_primitive(x)
        assert rail_lift(z,t)==x
        for j in (0,1,3,7):
            X=rail_lift(x,j);aa,yy=actual_step(X)
            assert (aa,yy)==(a+2*j,y)
            assert rail_primitive(X)==(z,t+j)
            rails+=1
    receipts=[]
    for x in (1,3,5,7,27,97,113,251,871,6171):
        d=rooted_receipt(x);d.pop("withdrawals");receipts.append(d)
        for j in (1,4):
            lift=rooted_receipt(rail_lift(x,j))
            assert lift["peak_depth"]==d["peak_depth"]
            if x>1:assert lift["tau"]==d["tau"]
    assert rooted_receipt(113)["peak_depth"]==0 and rooted_receipt(113)["rail_distance"]==1
    front=[]
    for h in range(1,65):
        x,n,d=minimum(h);assert d>=h and x<=2**(h+1)-1
        assert not front or x>=front[-1]["source"]
        for X in range(3,x,2):assert not first_extract(X,h)[0]
        assert first_extract(2**(h+1)-1,h)[0]
        front.append(dict(level=h,source=x,passage=n,depth=d))
    lifts=[]
    for x,w in ((1,()),(3,(1,4)),(7,(1,1,2,3,4))):
        for L,h in ((4,5),(12,10),(24,16)):
            y,ww,z=close_lift(x,w,L,h)
            assert first_extract(y,len(ww))[0]
            lifts.append(dict(anchor=x,binary_precision=L,run=h,source=str(y),depth=len(ww),endpoint=str(z)))
    tl=[threshold_read(2**(h+1)-1,h,h) for h in (3,8,20)]
    assert len({t["epoch"] for t in tl})==1 and all(t["true_depth"]==t["n"] for t in tl)
    tl.append(threshold_read(27,8,7))
    tl.append(threshold_read(3,4,4))
    assert tl[-1]["turn"]=="0" and tl[-1]["true_depth"]==0
    return dict(status="PASS: exact finite controls, unbounded frontier still open",
        target_decks=targets,rail_checks=rails,macro_root_minima=roots,
        rooted_receipts=receipts,phase_frontier=front,local_aliases=lifts,paid_thresholds=tl)

if __name__=="__main__":print(json.dumps(run(),indent=2))
