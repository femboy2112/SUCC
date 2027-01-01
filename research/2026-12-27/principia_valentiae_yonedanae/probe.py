"""Reproducible exact checks, including falsification/alias controls."""
import itertools
import json
from pathlib import Path
import sys
from fractions import Fraction as Q

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from valence import *
from observational_succ.ascensio_observers import decode_signed, masked_family

def brute_step(x):
    y=3*x+1
    a=0
    while y%2==0:
        y//=2
        a+=1
    return a,y

def check_raises(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError("negative control accepted")

def run():
    counts={}
    # Independent literal rail iteration and orbit partition, not phase formula.
    for r in range(1,6):
        M=7*3**r
        seen=set()
        for x in range(M):
            if x in seen:
                continue
            orb=[]
            z=x
            while z not in orb:
                orb.append(z)
                z=(4*z+1)%M
            assert z==x and len(orb)==3**r and len({v%3**r for v in orb})==3**r
            assert sum(v%3**r==0 for v in orb)==1
            seen.update(orb)
        assert len(seen)==M
        for x in range(M):
            y=phase_witness(x,r)
            assert y%M==x and y<=rail(39,3**r-1)
            assert phase((4*x+1)%M,r)==(phase(x,r)+1)%3**r
    counts["phase_residues"]=sum(7*3**r for r in range(1,6))
    # Literal root check for all seven anchor certificates.
    anchors={}
    for m in ANCHORS:
        w=trace(m)
        z=m
        for a in w:
            a2,z=brute_step(z)
            assert a==a2
        assert z==1
        anchors[str(m)]=list(w)
    # Every 3-slot inverse decomposition, exact split/join and carry relation.
    for x in range(1,20000,2):
        siblings,s,m=triad(x)
        assert siblings[s]==x and sum(z%3==0 for z in siblings)==1
        assert len({brute_step(z)[1] for z in siblings})==1
        assert join(*split(x))==x
        d=triad(m)[1]-s
        assert Q(4)**d*(3*x+1)-1==9*compress(x)
    counts["triad_lifts"]=10000
    assert [compress(x) for x in (1,7,39,13)]==[7,39,13,1]
    assert inverse(1,2)==1 and inverse(43,2)==57
    # Test arbitrary prescribed prefixes and source congruences with fresh held
    # out words and residues; independent literal replay including all carry.
    tested=0
    for n in range(4):
        for w in itertools.product((1,2,4),repeat=n):
            for b in (0,1,8,19):
                for compiler,M in ((compile_rail,9),(compile_joint,63)):
                    x,word=compiler(w,b,2,lower=11)
                    assert x>11 and x%M==b%M and word[:n]==w
                    y=x
                    for a in word:
                        actual,y=brute_step(y)
                        assert actual==a
                    assert y==1
                    A=Affine23.word(word)
                    assert 2**A.V==3**A.n*x+A.C
                    tested+=1
    counts["compiled_words"]=tested
    for n in range(5):
        for w in itertools.product((1,2,3,5),repeat=n):
            A=Affine23.word(w)
            assert decode_positive_word(A.n,A.V,int(A.C))==w
    counts["decoded_words"]=341
    check_raises(lambda: decode_positive_word(2,1,5))
    for r in range(1,6):
        A=3**r+1
        seed=Q(2,3)**r*Q(2**A+2,3)-1
        assert seed.denominator==1
        x=int(seed)
        for _ in range(r):
            a,x=brute_step(x)
            assert a==1
        assert brute_step(x)==(A,1)
    # Independent finite truncation (missing geometric tail) versus exact
    # recurrence; every residue through depth 3, different implementation.
    for n in range(1,4):
        nums,den=survival(n)
        prev,prevden=survival(n-1)
        M=3**(n+1)
        J=3**n+5
        for y in range(1,M):
            if y%3==0:
                continue
            y+=M if y%2==0 else 0
            a0=1 if y%3==2 else 2
            lower=sum((Q(3,4**(j+1))*Q(prev[inverse(y,a0+2*j)%(M//3)],prevden)
                       for j in range(J)),Q())
            assert lower<=Q(nums[y%M],den)<=lower+Q(1,4**J)
    assert survival_bound(1)==Q(20,21)
    assert survival_bound(2)==Q(67360,87381)
    assert survival_bound(3)==Q(3716744743371680,6004799503160661)
    assert expected_bound(5)<Q(127,20)
    # Partial disjoint boundary mass stays below one; one inverse edge law
    # and exact root affine identity agree. Not a proof of complete coverage.
    mass=Q()
    for m in range(3,3000,6):
        w=trace(m)
        A=Affine23.word(w)
        mu=discharge_mass(m)
        assert mu==Q(4,2**sum(a%2 for a in w))/(m+A.C/3**A.n)
        mass+=mu
    assert 0<mass<1
    counts["partial_boundary_contacts"]=500
    # Native chronological port and native source-admitted operational descent.
    x,w=compile_rail((1,2,1),0,1,lower=17)
    states,prefixes,lanes,transformed=native_route(x,w)
    assert states[-1]==1 and prefixes[-1].C>0
    check_raises(lambda: native_route(x,(w[0]+1,)+w[1:]))
    r=2
    M=7*3**r
    operands={"left":5,"alias":5+2*M,"different":11}
    epoch,family=phase_masks(r,operands)
    assert epoch==max(first_birth(3,r),first_birth(7,1))
    keys=dict(family.rows).keys()
    phase_target={k:(phase(k[1],r),phase_label(k[1])) for k in keys}
    assert len(family.descend(phase_target))==2
    check_raises(lambda: family.descend({k:k[1] for k in keys}))
    check_raises(lambda: masked_family(epoch-1,((3,r),(7,1)),operands))
    check_raises(lambda: decode_signed(tuple(zip((9,7),family.rows[0][1])),M))
    for key,turns in family.rows:
        assert tuple(int(d*t) for d,t in zip((9,7),turns))==(key[1]%9,key[1]%7)
    return {"counts":counts,"anchor_words":anchors,
            "survival_bounds":[str(survival_bound(n)) for n in range(1,6)],
            "expected_bound_d5":str(expected_bound(5)),
            "expected_bound_d5_decimal":float(expected_bound(5)),
            "partial_boundary_mass_decimal":float(mass),
            "native_epoch":epoch,
            "negative_controls":"compression cycle, same-depth inverse alias, wrong word, premature admission, unwrapped-target collision, insufficient signed aperture",
            "status":"PASS: finite exact checks; no universal termination asserted"}

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
