"""Finite actuator, angular birth moment and old-fibre controls. No pi oracle."""
from fractions import Fraction as F
from itertools import permutations
from math import prod, lcm, gcd, factorial
from collections import Counter
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
import json
import gzip
import hashlib

SRC=Path(__file__).resolve().parents[1]/"principia_holonomiae_arithmeticae/probe.py"
SPEC=spec_from_file_location("ha_source",SRC)
HA=module_from_spec(SPEC); SPEC.loader.exec_module(HA)
AP=HA.AP; DLG=HA.DLG; CV=HA.CV; B=16

def factor_chart(word):
    n=prod(word)
    Q=B
    while Q<=n+1: Q*=B
    k=len(word)
    # a+c sqrt(2), exact rather than evaluating an irrational in floats.
    a=F(0); c=F(1)
    for p in word:
        a=1+F(p,Q)*a; c=F(p,Q)*c
    digits=[prod(word[k-i:]) for i in range(k)]
    assert c==F(n,Q**k)
    assert a==sum((F(d,Q**i) for i,d in enumerate(digits)),F(0))
    digits_full=digits+[n]
    decoded=tuple(digits_full[i+1]//digits_full[i] for i in range(k-1,-1,-1))
    assert decoded==tuple(word)
    return Q,a,c,digits_full

def factors_receipt(factors):
    words=sorted(set(permutations(factors)))
    records=[]
    for w in words:
        Q,a,c,d=factor_chart(w)
        records.append({"word":w,"Q":Q,"a":str(a),"sqrt2_coefficient":str(c),"digits":d})
    k=len(factors)
    assert len(words)==factorial(k)//prod(factorial(v) for v in Counter(factors).values())
    points=sorted(F(r["a"]) for r in records)
    assert len(points)==len(set(points))
    gaps=[y-x for x,y in zip(points,points[1:])]
    if gaps: assert min(gaps)>=F(1,Q**(k-1)) and points[-1]-points[0]<1
    return {"n":prod(factors),"records":records,"min_gap":str(min(gaps)) if gaps else None}

def moments(word,n=4):
    a=DLG.coefficient_word(word)
    return [sum((k**r*v for k,v in enumerate(a)),F(0)) for r in range(n)]

def decode_jet(m,p,t):
    """Two-node finite field Prony: only four residues and aperture are supplied."""
    m0,m1,m2,m3=m
    H=(m0*m2-m1*m1)%p
    if not H: raise ValueError("singular two-node jet")
    s=(m0*m3-m1*m2)*pow(H,-1,p)%p
    v=(m1*m3-m2*m2)*pow(H,-1,p)%p
    roots=[k for k in range(t) if (k*k-s*k+v)%p==0]
    if len(roots)!=2 or t>p: raise ValueError("not two unique chronological nodes")
    lo,hi=roots
    A=(hi*m0-m1)*pow(hi-lo,-1,p)%p
    C=(m1-lo*m0)*pow(hi-lo,-1,p)%p
    assert A and C
    assert all((A*lo**r+C*hi**r)%p==w%p for r,w in enumerate(m))
    return lo,hi,A,C,H

def birth_receipt(k,j,t):
    n=AP.Native(k,j+t)
    word=n.kicks[j:j+t]
    mom=moments(word)
    H=mom[0]*mom[2]-mom[1]**2
    assert H==sum((a*b*(r-s)**2 for r,a in enumerate(DLG.coefficient_word(word))
                   for s,b in enumerate(DLG.coefficient_word(word)) if s<r),F(0))
    births=[]
    for p0 in DLG.first_birth_packets(n,j,t):
        p=p0["p"]; beta=p0["beta"]
        m=[DLG.p_primary(v,p) for v in mom]
        lo,hi,A,C,h=decode_jet(m,p,t)
        assert (lo,hi,A,C)==(p0["k_lo"],p0["k_hi"],beta,-B*beta%p)
        assert h==-B*beta**2*(hi-lo)**2%p
        assert H.denominator%(p*p)==0 and H.denominator%(p**3)!=0
        assert DLG.mod(p*p*H,p)==h
        # One-node negative control: all four moments consistent, but rank collapses.
        try: decode_jet([A*lo**r%p for r in range(4)],p,t)
        except ValueError: pass
        else: raise AssertionError("one node accepted")
        # Mutate chronology by exchanging the two complete raw impulse entries.
        swap=list(word); u,v=t-1-hi,t-1-lo
        swap[u],swap[v]=swap[v],swap[u]
        swap_diff=moments(swap)[0]-mom[0]
        d=hi-lo
        assert DLG.p_primary(swap_diff,p)==beta*(pow(B,d,p)-1)*(1+pow(B,1-d,p))%p
        births.append({"p":p,"n":p0["n"],"lane":p0["lane"],"source_sign":p0["sign"],
                       "earlier_edge":j+t-1-hi,"later_edge":j+t-1-lo,
                       "lo":lo,"hi":hi,"gap":d,"beta":beta,"moments":m,
                       "det":h,"swap_primary":DLG.p_primary(swap_diff,p)})
    return {"k":k,"j":j,"t":t,"raw":[str(x) for x in n.om[j:j+t+1]],
            "edges":n.edges[j:j+t],"moments":list(map(str,mom)),"det":str(H),
            "births":births,"birth_conductor_squared":str(prod(v["p"]**2 for v in births))}

def mul(z,w):
    a,b=z;c,d=w
    return a*c-b*d,a*d+b*c
def add(z,w): return z[0]+w[0],z[1]+w[1]
def scale(z,a): return z[0]*a,z[1]*a
def norm2(z): return z[0]**2+z[1]**2
def retarded(word,z):
    value=(F(0),F(0))
    # Retarded angular slit, sum b^(-r-1) f_r z^(r+1).
    for f in reversed(word):
        value=scale(mul(z,add(value,(f,F(0)))),F(1,B))
    return value
def angle_receipt(k,j,t):
    n=AP.Native(k,j+t); word=n.kicks[j:j+t]
    a=retarded(word,(F(1),F(0)))[0]
    assert a==n.om[j]-n.om[j+t]/B**t
    zlist=[(F(1),F(0)),(F(-1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]
    records=[]
    for z in zlist:
        assert norm2(z)==1
        v=retarded(word,z)
        # Independent forward power expansion.
        power=(F(1),F(0)); w=(F(0),F(0))
        for r,f in enumerate(word):
            power=mul(power,z); w=add(w,scale(power,f/B**(r+1)))
        assert w==v and norm2(v)<=a*a
        delta=add(v,(-a,F(0)))
        assert norm2(delta)<=4*a*a
        corrected=n.om[j]+delta[0]
        assert corrected==n.om[j+t]/B**t+v[0]
        records.append({"z":list(map(str,z)),"slit":list(map(str,v)),
                        "correction":list(map(str,delta)),"corrected_raw":str(corrected),
                        "corrected_deck":CV.floor(corrected),"corrected_fraction":str(corrected%1)})
    return {"k":k,"j":j,"t":t,"native_raw":str(n.om[j]),"end_raw":str(n.om[j+t]),
            "edges":n.edges[j:j+t],"native_slit":str(a),"charts":records}

def old_fibre(k,j,t,coupled=False):
    frame=HA.common_frame(k,j,t,coupled)
    q,D=int(frame["q"]),int(frame["D"])
    n=AP.Native(k,j+t-1); f=n.kicks[j:j+t-1]
    assert all((D*x).denominator==1 and int(D*x)%q==0 for x in f)
    def apply(x,i,sign):
        return B*x-f[i] if sign==1 else (x+f[i])/B
    # Two actual chronological operators, closed counterfactual commutator.
    checks=[]
    for i in range(len(f)-1):
        x=n.om[j]; u=apply(apply(x,i,1),i+1,1)
        v=apply(apply(x,i+1,1),i,1)
        assert u-v==(B-1)*(f[i+1]-f[i])
        loop=apply(apply(u,i,-1),i+1,-1)
        assert loop-x==(u-v)/B**2
        def addr(y):
            return DLG.mod(D*y,q)
        assert addr(u)==addr(v)==(B**2*frame["addresses"][0])%q
        assert addr(loop)==frame["addresses"][0]
        checks.append({"i":i,"raw_curvature":str(u-v),"loop_translation":str(loop-x),
                       "address":addr(loop)})
    return {"k":k,"j":j,"t":t,"q":q,"D":str(D),"chosen":frame["chosen"],
            "addresses":frame["addresses"],"raw_rows":frame["tagged_root_rows"],
            "edge_marks":frame["edge_marks"],"checks":checks}

def birth_partition(k,j,t):
    n=AP.Native(k,j+t); packets=DLG.first_birth_packets(n,j,t)
    P=prod(v["p"] for v in packets)
    profiles=[]; boundaries=set()
    D=lcm(*(x.denominator for x in n.om[j:j+t+1]))
    D0=n.om[j].denominator
    for v in packets:
        p=v["p"]; beta=v["beta"]; e=v["earlier_edge"]; l=v["later_edge"]
        # Normalize each row to terminal tick. Raw p-primary computed
        # independently, not by applying the expected step word.
        marks=[DLG.p_primary(n.om[r],p)*pow(B,j+t-r,p)%p for r in range(j,j+t+1)]
        want=[0 if r<=e else B*beta%p if r<=l else (B-1)*beta%p
              for r in range(j,j+t+1)]
        assert marks==want and len(set(marks))==3
        assert D%p==0 and D%(p*p)!=0 and D0%p!=0
        for r,mark in zip(range(j,j+t+1),marks):
            raw=D*n.om[r]; assert raw.denominator==1
            assert int(raw)*pow(B,j+t-r,p)%p==((D//p)*mark)%p
        profiles.append({"p":p,"beta":beta,"earlier":e,"later":l,"marks":marks})
        boundaries.update((e+1,l+1))
    vectors=list(zip(*(v["marks"] for v in profiles))) if profiles else [()]*(t+1)
    addresses=[HA.crt(list(v),[p["p"] for p in profiles]) for v in vectors] if profiles else [0]*(t+1)
    hist=Counter(addresses)
    edges=[j,*sorted(boundaries),j+t+1]
    lengths=[b-a for a,b in zip(edges,edges[1:])]
    assert len(hist)==len(lengths) and sorted(hist.values())==sorted(lengths)
    assert all((a==b)==(not any(j+r<x<=j+s for x in boundaries))
               for r,a in enumerate(addresses) for s,b in enumerate(addresses) if r<=s)
    return {"k":k,"j":j,"t":t,"P":str(P),"D":str(D),"D0":str(D0),"profiles":profiles,"addresses":list(map(str,addresses)),
            "boundary_ticks":sorted(boundaries),"lengths":lengths,
            "unweighted_gram":str(F(sum(l*l for l in lengths),(t+1)**2)),
            "weighted_unit_upper":str(F(max(lengths),t+1))}

def main():
    factors=[factors_receipt(w) for w in ((2,2,3),(2,3,5,7),(2,2,2,3,5))]
    births=[birth_receipt(*v) for v in ((1,64,13),(2,122,17),(1,495,12),(3,171,23))]
    assert all(r["births"] for r in births)
    angles=[angle_receipt(*v) for v in ((1,64,13),(2,122,17),(1,495,12))]
    old=[old_fibre(1,64,24,True),old_fibre(3,120,30)]
    partitions=[birth_partition(*v) for v in ((1,64,13),(2,122,17),(1,495,12),(3,171,23))]
    lock=DLG.exact_force_lock(1,64,13,96)
    assert moments(list(map(F,lock["shared_forces"])))==list(map(F,births[0]["moments"]))
    receipt={"factor_charts":factors,"birth_jet_windows":births,"angular_charts":angles,
             "old_fibre_controls":old,"birth_partitions":partitions,"wrong_seed":lock}
    here=Path(__file__).resolve().parent
    raw=(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode()
    compressed=gzip.compress(raw,compresslevel=9,mtime=0)
    (here/"receipt.json.gz").write_bytes(compressed)
    results={"receipt_sha256":hashlib.sha256(compressed).hexdigest(),
             "raw_receipt_sha256":hashlib.sha256(raw).hexdigest(),
             "raw_receipt_bytes":len(raw),"compressed_receipt_bytes":len(compressed),
             "factor_counts":[len(x["records"]) for x in factors],
             "birth_counts":[len(x["births"]) for x in births],
             "birth_gaps_with_plateaus":[(x["p"],x["gap"]) for r in births for x in r["births"] if x["gap"]>1],
             "old_q":[x["q"] for x in old],"closed_loops":[len(x["checks"]) for x in old],
             "nonzero_curvatures":[sum(bool(F(v["raw_curvature"])) for v in x["checks"]) for x in old],
             "angle_charts":sum(len(x["charts"]) for x in angles),
             "fresh_partition_cells":[len(x["lengths"]) for x in partitions],
             "fresh_partition_max_lengths":[max(x["lengths"]) for x in partitions],
             "exact_wrong_seed_lock":True}
    (here/"RESULTS.json").write_text(json.dumps(results,indent=2,sort_keys=True)+"\n")
    print(json.dumps(results,indent=2))
if __name__=="__main__": main()
