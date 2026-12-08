"""Exhaust a finite BBP selector window and verify the exact phase-memory cutoff."""
from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path
import json
import sys

repo=next(p for p in (Path.cwd(),*Path(__file__).resolve().parents)
          if (p/"provenance/IMPORT_MANIFEST.json").is_file())
sys.path.insert(0,str(repo/"research/2026-12-07/inferential_dichotomies"))
from marked_holdout import read_streams


def polynomial(k):
    return 960*k*k+1208*k+376


def tent_integer(phase,scale,depth,label):
    offset=(phase-label*(scale//2**depth))%scale
    return max(0,scale-2**depth*min(offset,scale-offset))


def run():
    # A small subset of the J=1 annulus, with other bits frozen, is feasible to exhaust.
    clock_range=range(17,47)
    editable=tuple(range(17,25))
    count=2**len(editable)
    digits=68
    scale=16**digits
    (tail,_),guard=read_streams(digits)
    alpha=3*scale+int(tail,16)
    tests=[(32,1,0),(40,2,1),(44,3,3),(47,2,2),(47,4,8)]
    shifts={k:polynomial(k)*(scale//16**(k+10)) for k in editable}
    for k in editable:
        den=prod(8*k+j for j in (1,4,5,6))
        force=sum(Fraction(c,8*k+j) for c,j in zip((4,-2,-1,-1),(1,4,5,6)))
        assert force*den==polynomial(k)
        assert 0<Fraction(den,16**10)<1
    scores,vectors,readings=[],[],{n:[] for n in clock_range}
    memory_checks=0
    for mask in range(count):
        previous=0
        phase_by_time={}
        for n in clock_range:
            if n in shifts and (mask>>(n-editable[0]))&1:
                previous+=shifts[n]
            local=sum(shifts[k] for i,k in enumerate(editable)
                      if n-10<k<=n and (mask>>i)&1)
            p=((alpha-previous)*16**n)%scale
            assert ((alpha-local)*16**n)%scale==p
            memory_checks+=1
            phase_by_time[n]=p
            readings[n].append(tent_integer(p,scale,2,1))
        value=Fraction(0)
        vector=[]
        for i,(end,depth,label) in enumerate(tests,1):
            centered=sum(tent_integer(phase_by_time[n],scale,depth,label)-(scale//2**depth)
                         for n in clock_range if n<end)
            vector.append(Fraction(centered,scale))
            value+=Fraction(centered**2,2**i*(16*scale)**2)
        scores.append(value)
        vectors.append(vector)
    best=min(scores)
    assert best<sum(scores)/count and best<scores[0]
    covariances=0
    for n,m in combinations(clock_range,2):
        if m-n<10:
            continue
        X,Y=readings[n],readings[m]
        assert count*sum(x*y for x,y in zip(X,Y))==sum(X)*sum(Y)
        covariances+=1
    assert covariances
    # An older kick that is fractional immediately before the cutoff is a mutation control.
    changes_before=sum(polynomial(k)%16!=0 for k in editable)
    assert changes_before>0
    # First significant and permanently integral ages for zero-based J=1.
    # Greedy conditional-mean selection evaluated independently from the full score optimum.
    def average(group):
        return [sum(vectors[mask][i] for mask in group)/len(group) for i in range(len(tests))]
    def subtract(left,right):
        return [a-b for a,b in zip(left,right)]
    def inner(left,right):
        return sum(a*b/2**i for i,(a,b) in enumerate(zip(left,right),1))
    group=list(range(count))
    total_mean=average(group)
    T=[Fraction(0)]*len(tests)
    paid=Fraction(0)
    for i,_ in enumerate(editable):
        current=average(group)
        sides=[[mask for mask in group if (mask>>i)&1==bit] for bit in (0,1)]
        inc=[subtract(average(side),current) for side in sides]
        assert all(a==-b for a,b in zip(*inc))
        choice=int(inner(T,inc[0])>0)
        move=inc[choice]
        assert inner(move,move)<=100
        paid+=inner(move,move)
        T=[a+b for a,b in zip(T,move)]
        group=sides[choice]
    assert len(group)==1 and T==subtract(vectors[group[0]],total_mean)
    assert inner(T,T)<=paid
    return dict(editable=list(editable),tests=len(tests),candidate_masks=count,
                first_minimizer_bits=format(scores.index(best),f"0{len(editable)}b")[::-1],
                number_of_minimizers=scores.count(best),strictly_beats_zero=True,
                conditional_selector_bits=format(group[0], f"0{len(editable)}b")[::-1],
                exact_conditional_increment_checks=len(editable),
                strict_improvement_over_uniform_mean=True,exact_memory_checks=memory_checks,
                exact_disjoint_covariances=covariances,
                ninth_tick_still_fractional=changes_before,
                certified_pi_digits_before_rational_truncation=digits,guard=guard)


def adversarial_patch():
    # An actual, late annulus at a critical spacing below 2J.
    J=512
    spacing=7*J//4
    annulus=16**J
    t=((annulus+20*J+spacing-1)//spacing)*spacing
    offsets=list(range(0,-10*J,-spacing))
    masks=2**len(offsets)
    length=J//masks
    margin=2
    assert t+J<16*annulus and length>margin
    modulus=16**(10*J)
    local_kicks=[polynomial(t+offset)*16**(-offset) for offset in offsets]
    shifts=[-sum(value for i,value in enumerate(local_kicks) if (mask>>i)&1)%modulus
            for mask in range(masks)]
    word=0
    for mask,shift in enumerate(shifts):
        start=mask*length
        mark=((-shift)%modulus)//16**(10*J-start-length)%16**length
        word=word*16**length+mark
    assert masks*length==J
    background=word*16**(10*J-J)
    count=0
    for mask,shift in enumerate(shifts):
        start=mask*length
        for n in range(start,start+length-margin):
            phase=(16**n*(background+shift))%modulus
            assert min(phase,modulus-phase)<=modulus//16**(start+length-n)
            count+=1
    return dict(annulus_log16=J,spacing=spacing,local_patterns=masks,subblock_length=length,
                detected_clocks_per_pattern=length-margin,all_mask_locks=count,
                single_common_baseline_word=True)


if __name__=="__main__":
    result=run()
    result["adversarial_patch"]=adversarial_patch()
    print(json.dumps(result,indent=2))
