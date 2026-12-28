"""Deterministic exact winding, resonance and source-relative innovation probes."""
from collections import defaultdict
from itertools import product
import json
from fibonacci_solenoid import *


def literal_beta_depth(a,b):
    if not a and not b:return None
    k=0
    while (a+b)%3==0:
        a,b=(2*a-b)//3,(a+b)//3;k+=1
    return k


def inverse_candidates(n,V,y):
    """Direct fixed-clock reverse tree; does not call carry DP."""
    if n==0:
        if V==0:yield y,()
        return
    for a in range(1,V-n+2):
        x,r=divmod((y<<a)-1,3)
        if r or x<1 or x%2==0:continue
        for z,w in inverse_candidates(n-1,V-a,x):
            yield z,w+(a,)


def actual_fixture(x,w,u,qs=(0,1,17,1000000)):
    f=meet(w,u);assert f["x"]==x
    test=candidate_innovation(x,w,u)
    r=test["end"]
    assert tuple(r["winner"])==u and test["exact_innovation"]>0
    assert all(z["displacement"]==0 for z in history(x,len(w)-1))
    assert min(r["states"])==x
    assert safe_interval(w)["upper"] is None
    assert all(2**sum(w[:i])<=3**i for i in range(1,len(w)+1))
    reverse=list(inverse_candidates(len(w),sum(w),r["y"]))
    assert len(reverse)==r["multiplicity"] and min(reverse)==(r["minimum"],u)
    lifts=[]
    for q in qs:
        X=f["x"]+q*f["dx"];Z=f["z"]+q*f["dz"]
        s=literal(X,w);t=literal(Z,u)
        assert min(s)==X and s[-1]==t[-1]==f["y"]+q*f["dy"]
        assert X-Z==r["displacement"]
        assert row(X,w)["minimum"]==Z
        lifts.append(dict(q=q,source=X,rival=Z,endpoint=s[-1],selected=s,winner=t))
    return dict(comparison=test,lifts=lifts,fibre=f,
                independent_inverse=reverse,profile=seam_profile(w,u),
                masks=[exact_gap_phase(r,d) for d in (0,1,2,ternary_digits(x-1))],
                native_gamma=gamma_gap(x,len(w)))


def run_probe():
    checks=defaultdict(int);rank=[];covers_rows=[]
    # Independent ideal-division control, including odd ramification levels.
    for a,b in product(range(-30,31),repeat=2):
        assert beta_depth(a,b)==literal_beta_depth(a,b)
        checks["beta_depth"]+=1
    assert beta_depth(1,-1)==1 and beta_depth(0,1)==0 # F beta fails odd layer
    for m in range(1,9):
        t=rank_period(m);q=3**m
        rank.append(dict(m=m,q=q,order=t,odd_F4_order=2*3**m))
        # Check F^4 on the odd ramification level with an independent ideal test.
        odd=2*m+1;ot=2*3**m
        # Reduce at a sufficient rational modulus to avoid gigantic exact powers.
        def identity_odd(k):
            mod=3**(m+1);Z=matpow(F,4*k,mod)
            ds=[literal_beta_depth(Z[0][i]-I[0][i],Z[1][i]-I[1][i]) for i in range(2)]
            return all(d is None or d>=odd for d in ds)
        assert identity_odd(ot) and not identity_odd(ot//2) and not identity_odd(ot//3)
        checks["odd_rank_period"]+=1
        A=I
        # Verify the independent iterative orbit of a primitive vector at each layer.
        v=(1,0);k=0
        while True:
            v=((v[0]+v[1])%q,v[0]);k+=1
            if v==(1,0):break
        assert k==t
        if m<=3:
            for a,b in product(range(q),repeat=2):
                z=(a,b)
                if not (a%3 or b%3):continue
                for divisor in (2,3):
                    if t%divisor==0:
                        M=matpow(F,t//divisor,q)
                        assert ((M[0][0]*a+M[0][1]*b)%q,
                                (M[1][0]*a+M[1][1]*b)%q)!=z
                checks["primitive_rank"]+=1
        checks["rank_period"]+=1
    for m in range(0,10):
        r=covers(Q(1,4),m)
        assert rational_order(r["arch"],m)==4*3**m
        assert rational_order(r["deck"],m)==3**m
        assert rational_order(r["paired"],m)==4
        assert (Q(r["arch"])+Q(r["deck"]))%3**m==Q(r["paired"])
        covers_rows.append(r);checks["winding"]+=1
    # Same native word, full carry, real and ternary limit lanes.
    ww,mm=fibonacci_blocks(16)
    fib=[];reverse=[];block_lanes={}
    for k in range(1,len(mm)):
        assert mm[k]==Mark.word(ww[k])
        a=mm[k]
        assert a.C%2==1 and rational_order(covers(a.c,3)["paired"],3)==2**a.V
        r=dict(k=k,word=ww[k],mark=a.packed())
        if k>=2:
            d,delta=quarter_commutator(a,mm[k-1])
            assert d==(-1)**k*a.P*mm[k-1].P//4
            assert delta==Q((-1)**k,4) and v3(d)==0
            r.update(commutator=d,normalized=str(delta),beta=2*v3(delta))
            if k>=3:assert d==-mm[k-1].P*fib[-1]["commutator"]
        if k+2<len(mm):
            jump=mm[k+2].c-a.c
            assert jump==a.h*mm[k+1].c and v3(jump)==a.n
            # Every reverse cut sees a bounded earlier prefix; independent carry replay.
            c=mm[k+2].c
            for j,letter in enumerate(reversed(ww[k]),1):
                c=reverse_prefix_carry(c,letter)
                assert c==Mark.word(ww[k+2][:-j]).c
                assert 0<=c<=Q(842,13)
                checks["reverse_cut"]+=1
            r.update(jump=str(jump),jump_v3=v3(jump))
        fib.append(r);checks["fib_block"]+=1
    for k in (14,15):
        lo,hi=limit_bracket(mm,k)
        low,high=(Q(79,5),Q(791,50)) if k%2==0 else (Q(321,20),Q(803,50))
        assert low<lo<hi<high
        r=dict(k=k,lower=str(lo),upper=str(hi),
               stable_residues=[residue(mm[k].c,m) for m in range(1,17)])
        reverse.append(r)
    for m in range(1,17):
        assert (residue(mm[15].c,m)-residue(mm[14].c,m))%3**m==residue(Q(1,4),m)
        checks["limit_phase"]+=1
    for field in ("n","V","P","H","C","B","D","c","h"):
        raw=[getattr(mm[k],field) for k in range(1,17)]
        out=gamma(raw,1,3);assert gamma(out,-1,3)==tuple(raw)
        # Factual block raw lanes, NOT ordinary microtime.
        if field in ("n","V","C","c"):
            block_lanes[field]=dict(raw=list(map(str,raw)),gamma=list(map(str,out)))
        checks["block_gamma"]+=1
    # Generalized block recursion and depth pricing; independent arbitrary blocks.
    alphabet=[(1,),(2,),(3,),(1,2),(2,1),(1,7),(2,4,1)]
    for A,B in product(alphabet,repeat=2):
        W,M=fibonacci_blocks(8,A,B);d0,z0=quarter_commutator(M[2],M[1])
        for k in range(2,9):
            d,z=quarter_commutator(M[k],M[k-1])
            assert z==(-1)**(k-2)*z0 and v3(d)==v3(d0)
            if d!=0:
                ok=meet(W[k]+W[k-1],W[k-1]+W[k]) is not None
                assert ok==(v3(d)>=M[k].n+M[k-1].n)
            checks["general_block"]+=1
    # Independent disjoint minimal Fibonacci-swap code. All 2^6 endpoints differ.
    blocks=[(ww[k]+ww[k-1],ww[k-1]+ww[k]) for k in range(2,8)]
    code={}
    for bits in product((0,1),repeat=len(blocks)):
        w=tuple(a for i,b in enumerate(bits) for a in blocks[i][b])
        m=Mark.word(w);r=residue(m.c,m.n)
        assert r not in code
        code[r]=bits
        checks["swap_code"]+=1
    for (r,b),(s,c) in product(code.items(),repeat=2):
        if r==s:continue
        j=max(i for i in range(len(b)) if b[i]!=c[i])
        suffix=sum(len(blocks[i][0]) for i in range(j+1,len(b)))
        assert v3(r-s)==suffix
        checks["swap_pair"]+=1
    # Independent small composition/seam checks.
    for n in range(2,6):
        for V in range(n,n+4):
            cells=list(words(n,V))
            for w,u in product(cells,repeat=2):
                p=seam_profile(w,u)
                assert p["total"]==carry(u)-carry(w)
                checks["seam"]+=1
    # A priced 2815 merger survives exactly ONE prefix depth, not two.
    W=(1,)*7+(2,5,1,1,3);U=(2,1,2,1,4,1,2,1,1,1,2,1)
    splices=[priced_splice((1,)*i,W,U) for i in range(4)]
    assert [s["intersects"] for s in splices]==[True,True,False,False]
    assert splices[1]["source_displacement"]==4
    lifted=actual_fixture(700927,(1,)+W,(1,)+U)
    assert lifted["comparison"]["exact_innovation"]==4
    # NEW simultaneous cancellation of two primitive synchronous seams:
    # neither term independently reaches the final ternary conductor.
    W=(1,2,1,1,1,1,1,1,1,1,2,6,1)
    U=(2,1,3,1,1,1,1,1,2,2,1,1,3)
    resonant=actual_fixture(1759003,W,U)
    p=resonant["profile"]
    assert p["cuts"]==[0,2,13] and p["low"]==11 and p["depth"]==13
    assert p["units"]==[2,16] and p["total"]==2*3**13
    assert [(t["i"],t["enter"],t["out"]) for t in p["relay"]]==[(2,2,0),(0,2,2)]
    assert resonant["comparison"]["exact_innovation"]==2
    assert resonant["comparison"]["end"]["fib34"]==35
    # Independent fixed-rank search through the Fibonacci chamber (all words).
    # Count two-seam resonances at first safe example aperture, not a universal law.
    scan=[]
    for n in range(4,14):
        found=None
        for V in range(n,(55*n-1)//34+1):
            bins=defaultdict(list)
            for w in words(n,V):
                c=carry(w)
                for d,u in bins[c%3**n]:
                    W0,U0=(w,u) if c<d else (u,w)
                    # Cheap sync-cut prefilter before doing full replay.
                    pv=pu=0;cut=[]
                    for i,(a,b) in enumerate(zip(W0,U0),1):
                        pv+=a;pu+=b
                        if pv==pu:cut.append(i)
                    if len(cut)<2:continue
                    p0=seam_profile(W0,U0)
                    low=p0["low"]
                    ds=[t["depth"] for t in p0["terms"] if t["depth"] is not None]
                    if low is not None and low<n and ds.count(low)>=2 and safe_interval(W0):
                        found=dict(n=n,V=V,words=[W0,U0],profile=p0,
                                   interval=safe_interval(W0))
                        break
                if found:break
                bins[c%3**n].append((c,w))
            if found:break
        scan.append(dict(n=n,found=found))
        if found:break
    assert scan[-1]["n"]==13 and scan[-1]["found"]["words"]==[W,U]
    # Exact parametric resonance, plus a bounded maximum comparison.
    families=[]
    for h in (*range(1,13),32,100):
        f=relay_family(h);checks["relay_family"]+=1
        if h<=12:
            r=history(f["x"],len(f["w"]))
            assert all(t["displacement"]==0 for t in r[:-1])
            assert r[-1]["displacement"]==2
            f["maximum_check"]=dict(first=r[-1]["n"],gap=2,word=r[-1]["winner"])
            checks["relay_maximum"]+=1
        if h in (1,2,12,32,100):families.append(f)
    rigidity=[]
    for k in range(2,10):
        w=ww[k]+ww[k-1];u=ww[k-1]+ww[k]
        # Choose orientation with positive carry advantage.
        if carry(w)>carry(u):w,u=u,w
        h=1;cap=1001
        while not fixed_relay(w,u,h,cap)["forced"]:h+=1
        f=fixed_relay(w,u,h,cap)
        assert f["forbidden"]==(k>=3)
        rigidity.append(f);checks["fixed_relay"]+=1
    # Actual paid reads on explicitly COMPUTED quotient operands. Raw deep
    # admission prices are recorded but not claimed to have been executed.
    paid=[]
    for d,ops in ((1,[0,2,16,18]),(2,[0,2,16,18]),(3,[0,2,16,18]),
                  (2,[0,2,4]),(3,[0,54]),(4,[0,54])):
        epoch,turns=paid_ternary(ops,d)
        assert [Q(t)*3**d for _,_,t in turns]==[x%3**d for x in ops]
        paid.append(dict(d=d,epoch=epoch,turns=turns));checks["paid"]+=len(ops)
    return dict(status="PASS: exact Eisenstein wraps, two parity limits, priced innovation",
                checks=dict(checks),rank=rank,winding=covers_rows,fib=fib,
                brackets=reverse,block_gamma=block_lanes,
                priced_splices=splices,lifted=lifted,resonant=resonant,
                bounded_resonance_scan=scan,paid=paid,families=families,rigidity=rigidity)
if __name__=="__main__":print(json.dumps(run_probe(),separators=(",",":")))
