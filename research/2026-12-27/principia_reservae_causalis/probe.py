"""Reproducible first-passage receipt; all comparisons exact."""
import json
from fractions import Fraction
from pathlib import Path
from reserve import *

def plain(q):
    if isinstance(q,Fraction):return str(q)
    raise TypeError(type(q))

def run():
    rows=[];last=0;direct_checks=0
    # Independently scan only up to the maximum discovered minimum, once.
    targets={}
    for k in range(1,40):
        z,vis=minimum(k);assert z.first>=last;last=z.first
        t,mod,lo,hi=direct_interval(z.word.labels)
        assert (t,mod,lo,hi)==(2*z.word.U+1,2*z.word.P,z.lo,z.hi)
        hit,w,states=literal(z.first,k);assert hit and w==z.word.labels
        assert len(w)<=horizon(k)
        rows.append(dict(k=k,x=z.first,n=len(w),V=z.mark.V,C=z.mark.C,
                         U=z.word.U,W=z.word.W,q=z.lo,hi=z.hi,
                         word=w,states=states,nodes_popped=vis,horizon=horizon(k),
                         F0=z.mark.F0,E=34*k-13*len(w)))
    for x in range(3,last+1,2):
        y=x;r=0;maxr=0
        for n in range(1,4*39+1):
            z=3*y+1;a=(z&-z).bit_length()-1;y=z>>a;r+=2-a
            if y<x:break
            if r>maxr:
                maxr=r;targets.setdefault(r,(x,n))
            if r==39:break
        else:raise AssertionError("finite horizon")
        direct_checks+=1
    for r in rows:assert targets[r["k"]]==(r["x"],r["n"])
    # Compare full (bounded+unbounded) exact carry frontiers to rank-only density
    # on small levels; investigate exact finite windows at higher levels.
    density=[]
    for k in range(1,8):
        f=density_by_frontier(k);d,h=asymptotic_density(k);assert d==f["density"]
        density.append(dict(k=k,**f))
    density_large=[]
    for k in (10,20,40,80,100,300):
        d,h=asymptotic_density(k);density_large.append(dict(k=k,density=d,last_rank_turn=h[-1][0]))
    windows=[]
    for m,k,X in ((3,5,1023),(3,20,4095),(13,10,8191),(1001,15,8191)):
        nodes=list(frontier(k,m,X))
        c=sum(z.count(X) for z in nodes)
        raw=sum(literal(x,k,m)[0] for x in range(m|1,X+1,2))
        assert raw==c
        windows.append(dict(m=m,k=k,X=X,nodes=len(nodes),hits=c))
    trow=RT.source();ports=[]
    for k in (1,4,7,20,21,25,26,29,39):
        z,_=minimum(k);e=authenticate(z,row=trow)
        ports.append(dict(k=k,raw=e["raw"],renewal=e["renewal"]))
    hostile=[]
    for k in (5,11,23,47):
        x,w,states=free_recharge(k)
        hostile.append(dict(k=k,x=x,word=w,states=states,renewal=renewal(states,w)))
    return dict(minima=rows,literal_seeds=direct_checks,density=density,
                density_large=density_large,windows=windows,
                talisman_row=trow[0],ports=ports,hostile=hostile,
                uniform_carry=uniform_carry_constants(),origin_calibration=[finite_origin_lamp(N) for N in (6,10,14)])

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,separators=(",",":"),default=plain))
