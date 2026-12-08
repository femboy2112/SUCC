"""One-lane, zero-seed BBP edits and the exact signs of all sampled minors."""
from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path
import json
import sys

repo = next(p for p in (Path.cwd(), *Path(__file__).resolve().parents)
            if (p / "provenance/IMPORT_MANIFEST.json").is_file())
sys.path.insert(0, str(repo / "research/2026-12-07/inferential_dichotomies"))
from marked_holdout import read_streams

LANES = (1, 4, 5, 6)
WEIGHTS = (4, -2, -1, -1)
CLOCKS = (8, 16, 32, 64, 128)
PROTECTED = (2, 3, 5, 7, 11)
FRESH = (5, 7, 11, 13)


def delta_bound(n):
    return min(Fraction(1, 16**n), Fraction(1, 2*(8*n*(n+1))**3))


def target_intervals():
    digits = 300
    (tail, _), guard = read_streams(digits)
    scale = 16**(digits+1)
    native = 3*16**digits + int(tail, 16)
    alpha = (Fraction(native, scale), Fraction(native+1, scale))
    # Preserve 30 digits then choose a known different digit before each suffix.
    prefix_length = 30
    prefix = native // 16**(digits+1-prefix_length)
    native_next = native // 16**(digits-prefix_length) % 16
    altered_prefix = 16*prefix + (native_next + 8) % 16
    start = Fraction(altered_prefix, 16**(prefix_length+1))
    concatenated, i = "", 1
    while len(concatenated)<digits:
        concatenated += format(i,"x")
        i += 1
    normal = start+Fraction(int(concatenated[:digits],16),16**(prefix_length+1+digits))
    targets = {"terminating": (start,start),
               "normal": (normal,normal+Fraction(1,16**(prefix_length+1+digits)))}
    return alpha, targets, guard


def determinant(matrix):
    a=[row[:] for row in matrix]
    value=Fraction(1)
    for i in range(len(a)):
        pivot=next((r for r in range(i,len(a)) if a[r][i]),None)
        if pivot is None:
            return 0
        if pivot!=i:
            a[i],a[pivot]=a[pivot],a[i]
            value=-value
        value*=a[i][i]
        for r in range(i+1,len(a)):
            factor=a[r][i]/a[i][i]
            for j in range(i+1,len(a)):
                a[r][j]-=factor*a[i][j]
    return value


def values(n,edit):
    nums=(4+edit,-2,-1,-1)
    return [Fraction(weight,8*n-8+lane) for lane,weight in zip(LANES,nums)]


def audit_minors(edits):
    clocks=(4, 8, 9, 16, 17, 32, 33, 64, 65)
    plain={n:values(n,0) for n in clocks}
    twin={n:values(n,edits.get(n,0)) for n in clocks}
    comparisons=0
    for k in range(1,5):
        for rows in combinations(clocks,k):
            for cols in combinations(range(4),k):
                read=lambda table: [[table[n][j] for j in cols] for n in rows]
                original,new=determinant(read(plain)),determinant(read(twin))
                assert original and new and (original>0)==(new>0)
                assert abs(new-original)<=abs(original)/2
                comparisons+=1
    return comparisons


def construct(alpha,target):
    dlo,dhi=target[0]-alpha[1],target[1]-alpha[0]
    previous=Fraction(0)
    old_modulus=1
    edits,offsets,summary={},{},[]
    for i,(n,nxt,prime) in enumerate(zip(CLOCKS,CLOCKS[1:],FRESH), start=1):
        d=8*n-7
        tol=delta_bound(n)/(4*d*16**n)
        tol_next=delta_bound(nxt)/(4*(8*nxt-7)*16**nxt)
        assert max(abs(previous-dlo),abs(previous-dhi))<tol
        modulus=prod(p**i for p in PROTECTED[:i+1])
        bound=min(tol,tol_next)
        den=1
        while Fraction(modulus,den)>=bound/3:
            den*=prime
        offset=Fraction(modulus*round((dlo+dhi)*den/(2*modulus)),den)
        assert max(abs(offset-dlo),abs(offset-dhi))<bound
        change=d*16**n*(offset-previous)
        assert 0<abs(change)<delta_bound(n) and (4+change)>0
        assert offset.numerator%modulus==0 and change.numerator%old_modulus==0
        assert change.denominator>old_modulus/delta_bound(n)
        extra=change.denominator
        for p in FRESH[max(0,i-2):i]:
            while extra%p==0:
                extra//=p
        assert extra==1
        edits[n], offsets[n]=change,offset
        previous,old_modulus=offset,modulus
        summary.append(dict(clock=n,protected_primes=i+1,precision=i,
                            numerator_denominator_bits=change.denominator.bit_length()))
    u=twin=Fraction(0)
    running=Fraction(0)
    prior=Fraction(0)
    missed=checks=0
    for n in range(1,128):
        if n in offsets:
            running=offsets[n]
        u=16*u+sum(values(n,0))
        twin=16*twin+sum(values(n,edits.get(n,0)))
        diff=twin-u
        assert diff==16**n*running
        force=diff-16*prior
        replayed=(8*n-7)*force
        assert replayed==edits.get(n,0)
        circle=((diff%1)-16*(prior%1))%1
        centered=circle if circle<Fraction(1,2) else circle-1
        assert (8*n-7)*centered==replayed
        if n in edits:
            assert edits[n]/((8*n-7)*16**n)!=edits[n]/((8*n+1)*16**(n+1))
            missed+=1
        prior=diff
        checks+=1
    return dict(stages=summary,unwrapped_and_circle_replays=checks,
                displaced_clock_failures=missed,minor_signs=audit_minors(edits))


def sharp_rank():
    out=[]
    for n in [9,31,64]:
        table=[values(r,0) for r in range(n,n+4)]
        original=determinant(table)
        cofactor=determinant([row[1:] for row in table[1:]])
        leverage=table[0][0]*cofactor/original
        change=-4/leverage
        table[0]=values(n,change)
        assert 4+change>0 and determinant(table)==0
        out.append(dict(clock=n,killed_rank=4,change=str(change)))
    return out


def block_code():
    # Read fixed authentic words; exhaust the entire two-digit replacement alphabet.
    (digits,_),_=read_streams(96)
    tape="3"+digits
    checks=0
    for n,h in [(5,15),(27,39),(48,69)]:
        old=int(tape[h:h+2],16)
        left=int(tape[:h],16)
        suffix=int(tape[h+2:],16)
        expected=[]
        for new in range(256):
            d=8*n-7
            change=Fraction(d*(new-old),16**(h+2-n))
            shifted=Fraction(int(tape,16),16**len(tape))+change/(d*16**n)
            num=(left*256+new)*16**(len(tape)-h-2)+suffix
            assert shifted==Fraction(num,16**len(tape))
            expected.append(change)
            checks+=1
        assert len(set(expected))==256
    return checks


if __name__=="__main__":
    alpha,targets,guard=target_intervals()
    print(json.dumps(dict(targets={key:construct(alpha,x) for key,x in targets.items()},
                          certified_pi_digits=300,guard=guard,rank_controls=sharp_rank(),
                          distinct_block_edits=block_code()),indent=2))
