from pathlib import Path
import sys,itertools,json
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from path_integral import *

def literal(x,n):
    w=[]
    for _ in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        w.append(a);x=y
    return tuple(w),(x-1)//2

def run():
    ctests=0
    for p in (2,3):
        for d in range(5):
            for h in range(-p**d,p**d+1):
                assert character_sum(p,d,h)==int(h%p**d==0);ctests+=1
    words=lifts=0
    for n in range(5):
        for w in itertools.product((1,2,3,4),repeat=n):
            t=tape(w);assert decode_tape(t)==w
            assert t.bit_count()==n+1
            if w:assert tape(w[1:])==(t-1)//2**w[0]
            s=Signal.word(w);s.native();U,W=s.canonical()
            assert contact(s)==int(W==0)
            for q in (0,1,2):
                k=U+q*s.P;l=W+q*s.H
                assert legal(s,k) and literal(2*k+1,n)==(w,l)
                assert conductor(s)==s.H//gcd(s.H,l)
                if s.V<=10:assert character_sum(2,s.V,s.H*k+s.B)==1
                assert character_sum(3,n,s.B)==contact(s)
                lifts+=1
            words+=1
    sums=0
    for x in range(1,22,2):
        for n in range(5):
            total,root,(w,k,phi)=path_sum(x,n)
            assert literal(x,n)==(w,k) and root==int(k==0)
            if 2**n>(x-1)//2:assert phi==root
            sums+=1
    phases=cheap=0;selected=[]
    for x in (1,3,7,9,27,97,251,871):
        states,ss,qq,mass,ground,error=phase_history(x,45)
        for n,s in enumerate(ss):
            phases+=1;cheap+=int(shallow_depth((x-1)//2,n)<n)
        selected.append(dict(seed=x,nonroot_prefixes=ground.count(0),
                             phase_orders=list(qq[:10]),last_phase_order=qq[-1]))
    # Full character pinning without the fixed-source binary exhaustion is false:
    # a=2 at source x=9 is legal, ends at x=7, but centered forcing B=0.
    s=Signal.word((2,));assert legal(s,4) and contact(s) and literal(9,1)==((2,),3)
    # Shallow 3^1 aliases the two-letter root contact with a nonroot center.
    words2=((1,4),(2,4),(1,1))
    epoch1,r1=paid_phases(words2,1);epoch2,r2=paid_phases(words2,2)
    assert [r[-1] for r in r1]==[1,1,3]
    assert [r[-1] for r in r2]==[1,3,9]
    # Fractional extension fixed point / signed all-one nonroot pole control.
    assert (3*Q(1,5)+1)/8==Q(1,5)
    for n in range(10):
        assert conductor(Signal.word((1,)*n))==3**n
    # Formal periodic control for scaled positive conductor generating series:
    # coefficients (1,1/3,1/9) give nonzero DC and two nontrivial modes.
    assert periodic_receipt((1,3,9))==(1,Q(1,3),Q(1,9))
    assert tape((1,1,2,3,4))==2199
    assert tuple(decode_tape(2199))==(1,1,2,3,4)
    # Paired moduli 2,3 cannot detect the outside-localization denominator 5.
    assert v(Q(1,5),2)==v(Q(1,5),3)==0
    return dict(status="PASS: exact finite controls; no global root assertion",
        cyclotomic_sums=ctests,words=words,lifts=lifts,path_sums=sums,
        phase_prefixes=phases,strictly_smaller_apertures=cheap,
        seed_receipts=selected,talisman=[dict(epoch=epoch1,rows=r1),dict(epoch=epoch2,rows=r2)],
        controls=["early phase pin without root","shallow ternary contact",
                  "signed all-one branch","fractional fixed point 1/5","formal period-three spectrum"])
if __name__=="__main__":print(json.dumps(run(),indent=2))
