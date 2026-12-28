"""Independent finite source aperture; never used as a global depth cutoff.

A capped cell tree is compared at every cut against literal seed
replay with the authentic shared maximum bucket. Full key birth/death
marks are recorded. The cap is enough to certify an uncapped minimum
WHEN a survivor exists inside it, not to claim absence outside the cap.
"""
from spectral_exhaustion import *
import json

def run_frontier(cap=32767,limit=66):
    if cap!=32767 or limit!=66:raise ValueError("declared holdout aperture")
    layer=[Cell((),13,13,1,1,0,0,0,(cap-13)//2+1)]
    rows=[];marks={};certs={};selected=(27,703,1407,10087,15039)
    # Literal per-seed forward state (y,V,C), incremented independently
    # without rebuilding all past same-rank buckets at each cut.
    literal={x:(x,0,0) for x in range(13,cap+1,2)}
    for n in range(limit+1):
        xs=set()
        for p in layer:
            assert p.count is not None
            for k in range(p.count):
                x=p.source(k);assert 13<=x<=cap and x not in xs;xs.add(x)
        # Independent incremental finite candidate census at every cut,
        # using literal chronological tests (same native bucket dependency).
        assert xs==set(literal)
        if n in (36,37,50,51,60,65,66):
            print(f"holdout cut {n}: {len(xs)} actual sources",file=sys.stderr,flush=True)
        row=dict(depth=n,count=len(xs),minimum=min(xs) if xs else None,
                 cell_count=len(layer))
        if n>=36:row["sources"]=sorted(xs)
        rows.append(row)
        if not xs:
            assert n==66;break
        nxt=[a.child for p in layer for a in children(p)]
        nextxs={p.source(k) for p in nxt for k in range(p.count)}
        nextliteral={}
        for x,(y,V,C) in literal.items():
            v=3*y+1;a=(v&-v).bit_length()-1
            y1=v//2**a;V1=V+a;C1=3*C+2**V
            if y1<x:continue
            H=3**(n+1)
            assert 34*V1<55*(n+1) and 2**V1*y1==H*x+C1
            if bucket(n+1,V1,C1%H).carry!=C1:continue
            nextliteral[x]=(y1,V1,C1)
        assert nextxs==set(nextliteral)
        literal=nextliteral
        for p in layer:
            if p.count==1 and p.first in selected:
                if p.first not in marks:marks[p.first]=p.record()
                if p.first not in nextxs:
                    certs[p.first]=dict(depth=n+1,**death_receipt(p))
        layer=nxt
    assert rows[36]["minimum"]==27 and rows[37]["minimum"]==703
    assert rows[50]["minimum"]==703 and rows[51]["minimum"]==10087
    assert rows[60]["minimum"]==10087 and rows[65]["sources"]==[10087]
    assert rows[66]["count"]==0
    assert certs[27]["depth"]==37 and certs[703]["depth"]==51 and certs[10087]["depth"]==66
    assert certs[27]["y"]==23 and certs[703]["y"]==157 and certs[10087]["y"]==961
    # Coefficientwise global PGF upper bound whenever all smaller odds
    # have been excluded by the complete finite cap census.
    bounds=[]
    for n,start in ((37,703),(51,10087),(66,32769)):
        a=2*start-1
        bounds.append(dict(depth=n,first_possible_source=start,
                           pgf_numerator_exponent=a,
                           W2_upper=str(Q(1,a*a)+Q(1,4*a))))
    return dict(status="PASS: capped source exhaustion and global upper bounds",
                cap=cap,depth=limit,rows=rows,marks=marks,death_certificates=certs,
                global_bounds=bounds)
if __name__=="__main__":
    print(json.dumps(run_frontier(),sort_keys=True,indent=2))
