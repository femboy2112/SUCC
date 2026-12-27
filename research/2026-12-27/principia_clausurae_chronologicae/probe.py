"""Executable controls for closure gates and false shortcuts."""
from pathlib import Path
from math import comb
import json
import sys
from fractions import Fraction as Q
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from closure import *

def literal_step(x):
    a=0;y=3*x+1
    while y%2==0:y//=2;a+=1
    return a,y

def reject(fn):
    try:fn()
    except ValueError:return
    raise AssertionError("negative control accepted")

def run():
    ground,virtual,backtrack,shift,w,causal,half=renormalizers()
    assert ground.affine(1)==virtual.affine(1)==causal.affine(1)==1
    assert w.affine(3)==1 and backtrack==Affine23()
    assert ground.affine.slope**2*half.affine.slope==causal.affine.slope
    # Verify determinant ±1 on exponent columns (V,n). Actual root loops
    # supply only (2,1); the other column includes a translated source.
    assert ground.V*causal.n-causal.V*ground.n==-1
    for t in range(100):
        aa,bb,A=root_cospan(3,(1,4),t)
        assert aa==(64*t+3,96*t+5,18*t+1)
        assert bb==(32*t+1,24*t+1,18*t+1)
    # A fixed-rank translated square is not always possible even inside
    # the verified root basin. Root loop padding does not change V-2n.
    assert translated_defect(3)==2
    rooted=0
    for x in range(1,200,2):
        word,states=trace(x)
        if not word:continue
        for t in (0,1,5):
            aa,bb,A=root_cospan(x,word,t)
            for path,labels in ((aa,word),(bb,(2,)*len(word))):
                assert all(literal_step(y)==(a,z) for y,a,z in zip(path,labels,path[1:]))
            rooted+=1
    # Exact sparse-moment tests, including signed cancellation and giant index.
    polynomials=[{0:-1,3:1},{0:2,1:-3,4:1},{0:1,1:-2,2:1},
                 {0:1,1009:-2,1000003:1},{2:-3,5:4,11:-5,17:4}]
    for p in polynomials:
        assert not sparse_gate(p,len(p))
        hankel_receipt(p)
    assert moments({0:1,1:-2,2:1},2)==(0,0,1)
    assert sparse_gate({},1)
    alias=finite_mask_alias(567,7)
    assert not sparse_gate(alias,2)
    epoch,jets,bound,f=paid_moment_receipt(1,8)
    assert epoch==61 and jets==(0,16,280) and f=={26:1,10:-1}
    reject(lambda:decode_signed(((81,Q(0)),(7,Q(0))),284))
    # A large number of short coefficient witnesses do not buy first jets.
    short=[]
    for N in (8,30,100,1000,10000):
        chain=coefficient_witness(1,N);f=residual(1,chain)
        assert len(chain)<=4 and all(i>=N for i in f)
        j=moments(f,1);assert j[0]==0 and j[1]!=0
        short.append({"N":N,"support":sorted(f.items()),"first_jet":j[1]})
    # Rational splitting: norm squared 2/N, L1 exactly two. Every member
    # of each pre-split cospan is an actual integer-labelled edge.
    norms=[]
    for N in (1,2,5,10,50,200):
        r,chain=averaged_tail(1,N)
        assert all(literal_step(e.x)==(e.a,e.y) for _,e in chain)
        assert sum(abs(c) for c in r.values())==2
        assert sum(c*c for c in r.values())==Q(2,N)
        norms.append({"copies":N,"l1":"2","l2_squared":str(Q(2,N))})
    # Rail-invariant but non-Collatz-invariant hostile indicator.
    N=1024
    b=tuple(rail_control(k) for k in range(N+1))
    assert b[0]==0 and b[1]==1
    assert all(b[k]==b[rail_index(k,1)] for k in range(N+1) if rail_index(k,1)<=N)
    ds=(b[0],)+tuple(v-u for u,v in zip(b,b[1:]))
    intervals=jump_intervals(1,N)
    for lo,hi in intervals:
        assert sum(ds[lo+1:hi+1])==1 and sum(v*v for v in ds[lo+1:hi+1])>=1
    # Declared address lane, not an original chronology. Native order-one
    # finite recurrence against independent literal recursion.
    g=gamma(ds[:64],1,Q(1,16))
    independent=[]
    for x in ds[:64]:independent.append(Q(x)+(independent[-1]/16 if independent else Q()))
    assert g==tuple(independent)
    assert sum(v*v for v in ds[:64])<=Q(17,16)**2*sum(v*v for v in g)
    # Independent literal RC first-passage minima, with exact all-one cap.
    minima=[]
    for k in range(1,32):
        m,ww,ss=reserve_minimum(k)
        assert all(literal_step(y)==(a,z) for y,a,z in zip(ss,ww,ss[1:]))
        assert all(v>=m for v in ss) and 2*len(ww)-sum(ww)==k
        minima.append({"k":k,"minimum":m,"word_length":len(ww),"horizon":reserve_horizon(k)})
    assert minima[19]["minimum"]==27 and minima[20]["minimum"]==703
    cert=cap_certificate(701,21)
    assert len(cert)==351
    reject(lambda:cap_certificate(703,21))
    for x,word in cert.items():
        assert replay(x,word)[0][-1]==1
    return {"status":"PASS: finite exact gates, no global closure asserted",
            "translated_debt_defect_3":2,"root_cospans":rooted+100,
            "paid_moments":{"epoch":epoch,"jets":list(jets),"bound":bound},
            "finite_jet_alias":alias,"short_witnesses":short,
            "rational_splitting":norms,"rail_jump_blocks":len(intervals),
            "reserve_minima":minima,"finite_cap":{"cap":701,"level":21,"rooted":len(cert),
            "max_first_hit_steps":max(map(len,cert.values()))},
            "controls":["rank-matched translated square fails at 3→5",
              "nonzero sparse finite masked jet alias","coefficient witness first jet nonzero",
              "rational L2 averaging loses integer threshold","rail-only model not actual Collatz",
              "reserve gate rejects 703 at level 21"]}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
