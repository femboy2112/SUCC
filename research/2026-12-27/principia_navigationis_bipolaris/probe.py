from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from bipolar import *

def literal(x):
    a=0;t=3*x+1
    while t%2==0:t//=2;a+=1
    return a,t

def literal_block(x):
    w=[]
    while x!=1:
        a,x=literal(x);w.append(a)
        if a!=2:break
    return tuple(w),x

def literal_count(x,k):
    n=0
    while x!=1 and n<k:
        a,x=literal(x);n+=a!=2
    return n

def literal_root(x,k):
    n=0
    while x!=1 and n<k:
        a,x=literal(x);n+=a!=2
    return x==1

def run():
    pairs=blocks=phase=bracket=gatechecks=0
    regimes={};examples={};charges=[]
    for x in range(1,80,2):
        for y in range(1,80,2):
            rec=pair_step(x,y)
            assert (rec["a"],rec["u"])==literal(x) and (rec["c"],rec["z"])==literal(y)
            pairs+=1
            if x!=y and rec["a"]!=rec["c"]:
                label=("odd_gap" if (rec["a"]-rec["c"])%2 else
                       "distinct_charge_depths" if rec["m"]+1!=v(rec["J"],3) else
                       "exact_cancellation" if rec["D"]==0 else "extra_cancellation" if rec["M"]>v(rec["J"],3) else "equal_depth_no_extra")
                regimes[label]=regimes.get(label,0)+1
                examples.setdefault(label,rec)
    assert set(regimes)=={"odd_gap","distinct_charge_depths","exact_cancellation","extra_cancellation","equal_depth_no_extra"}
    families=[]
    for x,y in ((7,85),(27,1),(31,7),(5,21),(97,27),(1,1)):
        rec=paired_history(x,y,30);families.append(rec);charges.extend(rec["lane"])
    for x in range(3,1000,2):
        rec=block(x);assert (rec["w"],rec["z"])==literal_block(x)
        assert macro_inverse(rec["z"],rec["k"],rec["s"],rec["a"]-2 if rec["s"]==2 else None)==x
        blocks+=1
    for z in (1,5,7,11):
        for k in range(3):
            for N in range(3,26,2):
                for m in range(3):
                    A,L=macro_phase(z,k,N,m)
                    M=3**(k+m+1);b=2*k+2
                    assert A==next(t for t in range(1,L+1) if (2**b*(pow(2,t,M)*z-1)-3**(k+1)*(N-1))%M==0)
                    phase+=1
                    st=macro_state(z,k,N,m,A);nxt,j,J=macro_lift(st)
                    assert nxt["t"]==macro_phase(z,k,N,m+1)[0] and j==(-st["q"])%3
                    charges.extend((st["q"],J))
                    lo,hi=macro_brackets(z,k,N,m)
                    cap=2*L+N.bit_length()+12
                    def legal(t):
                        x,r=divmod(2**(2*k+2)*(2**t*z-1),3**(k+1))
                        return None if r or (x+1-N)%3**m else x+1
                    values=[(t,legal(t)) for t in range(1,cap+1)]
                    vals=[(t,x) for t,x in values if x is not None]
                    ls=[(t,x) for t,x in vals if x<=N];hs=[(t,x) for t,x in vals if x>=N]
                    assert (None if lo is None else (lo["t"],lo["x"]))==(ls[-1] if ls else None)
                    assert (None if hi is None else (hi["t"],hi["x"]))==(hs[0] if hs else None)
                    bracket+=1
    for z in (1,3,5,7,11):
        for N in range(3,34,2):
            for m in range(3):
                for bits in range(1,8):
                    g=gate_candidates(z,N,m,bits);b=v(N-1,2)
                    if b>=bits:assert g is None;continue
                    k=(b-1)//2;s=b-2*k
                    vals=[]
                    if s==1:
                        r,rem=divmod(z-2,3**(k+1))
                        if not rem and r>0 and r%2:
                            vals=[1+2**b*r]
                    else:
                        cap=4*3**(k+m)+bits+N.bit_length()+20
                        for t in range(1,cap+1):
                            r,rem=divmod(2**t*z-1,3**(k+1))
                            if not rem and r>0 and r%2:vals.append(1+2**b*r)
                    vals=[x for x in vals if (x-N)%2**bits==0 and (x-N)%3**m==0]
                    lower=[x for x in vals if x<=N];upper=[x for x in vals if x>=N]
                    expected=tuple(dict.fromkeys(([lower[-1]] if lower else [])+([upper[0]] if upper else [])))
                    assert g==expected,(z,N,m,bits,g,expected)
                    gatechecks+=1
    # Signed balanced correction, including forced negative exponent correction.
    A,L=macro_phase(1,1,7,1)
    for h in range(1,4):
        st=macro_state(1,1,7,1,A+h*L)
        if (-st["q"])%3==2:
            nxt,j,J=macro_lift(st,True);assert j==-1 and J<0;break
    else:raise AssertionError("balanced witness missing")
    negative=dict(before=st,after=nxt,j=j,J=J)
    # Exact root terminal block family and converse.
    terminals=[]
    for k in range(4):
        for j in (3**k,2*3**k):
            x=1+4**(k+1)*(4**j-1)//3**(k+1)
            rec=block(x);assert rec["z"]==1 and rec["k"]==k and rec["a"]==2+2*j
            terminals.append(rec)
    # Recharge at any prescribed binary depth, despite spending a disagreement.
    recharge=[]
    for h in range(1,15):
        y=1 if h%2==0 else 5
        r=(2**h*y-1)//3
        x=1+2*r
        rec=block(x);assert rec["b"]==1 and core(rec["z"]-1)[0]==h
        recharge.append(rec)
    # Bounded mismatch budget and minimum frontier, checked against literal forward division.
    checks=0
    for x in range(1,202,2):
        for k in (0,1,2,3,5,10,20):
            r=mismatch_budget(x,k)
            assert r["n"]==literal_count(x,k);checks+=1
    mins=[]
    for k in range(1,33):
        x=minimum(k);assert literal_count(x,k)==k
        assert all(literal_count(y,k)<k for y in range(3,x,2))
        mins.append(x)
    assert mins==sorted(mins)
    # Longer all-one blocks rule out uniform finite disagreement count.
    allone=[]
    for k in (1,3,10,32,64):
        x=2**(k+1)-1;rec=mismatch_budget(x,k)
        assert all(row["a"]==1 and row["k"]==0 for row in rec["rows"])
        allone.append(dict(n=k,source=x,endpoint=rec["endpoint"],cost=rec["cost"]))
    zipperchecks=hits=0;zip_receipts=[]
    for x in range(1,100,2):
        for n in (0,1,2,4,8,16,32):
            V,_=mismatch_aperture(99,n)
            hit=macro_zipper(x%2**(V+1),x%9,2,99,n)
            expect=literal_root(x,n)
            assert expect==mismatch_budget(x,n)["root"]
            assert (hit is not None)==expect
            if hit:
                assert hit["source"]==x and len(hit["blocks"])<=n
                hits+=1
                if x in (7,27,97) and n==32:zip_receipts.append(hit)
            zipperchecks+=1
    # A mismatched ternary address rejects an otherwise valid bounded binary witness.
    assert macro_zipper(7,8,2,99,8) is None
    ng=[macro_gamma(1,1,7,3),macro_gamma(5,0,17,3)]
    for g in ng:charges.extend(s["q"] for s in g["states"]);charges.extend(g["charges"])
    epoch,turns=paid_ternary(charges+[0,9],2)
    assert turns[-1][2]==turns[-2][2]=="0"
    return dict(status="PASS: exact bipolar transport and mismatch compilers",
                pair_checks=pairs,regimes=regimes,examples=examples,block_checks=blocks,
                phase_checks=phase,bracket_checks=bracket,binary_gate_checks=gatechecks,
                budget_checks=checks,minima=mins,paired_histories=families,
                terminal_blocks=terminals,recharge=recharge,allone=allone,
                negative_lift=negative,paid_epoch=epoch,
                paid_turn_count=len(turns),paid_turns=turns,
                zipper_checks=zipperchecks,zipper_hits=hits,zipper_receipts=zip_receipts,macro_gamma=ng,
                selected_root=mismatch_budget(27,32,True))
if __name__=="__main__":print(json.dumps(run(),separators=(",",":")))
