"""Exact rational phase-group-algebra checks for Lorentz/Radialis."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from bisect import bisect_right
from itertools import product
from pathlib import Path
import importlib.util
import json

spec = importlib.util.spec_from_file_location(
    "rp", Path(__file__).resolve().parent.parent /
    "principia_rigiditatis_riesz_pascalis/probe.py")
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)


def add(dst, src, factor=1):
    for q, c in src.items():
        dst[q] += factor*c
    return dst


def clean(x):
    return {q: c for q, c in x.items() if c}


def pair(xs, ys, ell=None, p=None):
    """Formal sum of signed phases, with optional MATCHED-bin mask."""
    out = Counter()
    for s, q, m in xs:
        for t, w, n in ys:
            if ell is None or (ell[0]*(m[0]-n[0])+ell[1]*(m[1]-n[1])) % p == 0:
                out[(q-w) % 1] += s*t
    return out


def mismatch(xs, ys, ell, p):
    return add(pair(xs, ys), pair(xs, ys, ell, p), -1)


def mark_atoms(cohort, at, gamma, v, p):
    t = (p+1)//2
    a, b = gamma
    out = []
    for N, M, *_ in cohort:
        X, Y = at(N), at(M)
        for s, x, y in [(1, a, b+v), (-1, a+v, b)]:
            out.append((s, (x*X+y*Y)%1,
                        (x*pow(16,N-t,p)%p, y*pow(16,M-t,p)%p)))
    assert [(s,q,(m[0]+m[1])%p) for s,q,m in out] == rp.atoms(cohort,at,gamma,v,p,t)
    return out


def projection_check(p, A, C):
    """Independent combinatorial projector and metric-conjugacy oracle."""
    coords = list(product(range(p), repeat=2))
    ell = (1,1)
    ell2 = (pow(16,A,p),pow(16,C,p))
    def lab(m,e): return (m[0]*e[0]+m[1]*e[1])%p
    assert set(Counter(lab(m,ell) for m in coords).values()) == {p}
    joint = Counter((lab(m,ell),lab(m,ell2)) for m in coords)
    distinct = ell2[0] != ell2[1]
    assert (len(joint)==p*p and set(joint.values())=={1}) if distinct else (len(joint)==p and set(joint.values())=={p})
    # Kernel P_ell P_ell' entry counts are joint-fiber counts/p^2.
    # Independently verify the pullback via explicit mark permutation.
    perm = [(m[0]*ell2[0]%p,m[1]*ell2[1]%p) for m in coords]
    assert len(set(perm))==p*p
    assert [lab(m,ell2) for m in coords]==[lab(m,ell) for m in perm]
    # Metric eigenvalue check via independent basis vectors on the quotient:
    # constant; fiber difference; difference within one selected fiber.
    def metric(y):
        a=defaultdict(int)
        for m,c in y.items():a[lab(m,ell)]+=c
        return sum(y.values())**2-sum(x*x for x in a.values())
    assert metric({m:1 for m in coords}) == p*p*(p*p-p)
    assert metric({m:(1 if lab(m,ell)==0 else -1 if lab(m,ell)==1 else 0) for m in coords}) == -2*p*p
    assert metric({(0,0):1,(1,p-1):-1}) == 0
    return distinct


def sweep(blocks, p, ell, A, C, gamma, v):
    D=len(blocks);B=sum(len(b) for b in blocks)//2
    def W(a,r):return [x for b in blocks[max(0,a):max(0,min(D,a+r))] for x in b]
    # W slices with start past D are empty; negative upper endpoints clamped.
    M = max(Counter((ell[0]*m[0]+ell[1]*m[1])%p for b in blocks for _,_,m in b).values())
    a,b=gamma
    deg=all((x%p or y%p) for x,y in [(a,b+v),(a+v,b)])
    if deg: assert M <= 2*max(A,C)*(1+B//rp.tr.order(p))
    def G(r, e):
        out=Counter()
        count=0
        for a in range(1-r,D):
            z=W(a,r);count+=len(z)
            add(out,pair(z,z,e,p))
        assert count==2*B*r
        return out
    def near(r):
        out=Counter()
        for i in range(D):
            for j in range(D):
                if abs(i-j)<=r:add(out,mismatch(blocks[i],blocks[j],ell,p))
        return out
    def signedG(r):return add(G(r,None),G(r,ell),-1)
    for r in sorted({1,2, min(4,D),D}):
        lhs=signedG(r+1);add(lhs,signedG(r),-1)
        assert clean(lhs)==clean(near(r))
        for e in (None,ell):
            lhs=G(2*r,e);add(lhs,G(r,e),-4)
            det=Counter(); count=0
            for a in range(1-2*r,D):
                z=W(a,r)+[(-s,q,m) for s,q,m in W(a+r,r)]
                count+=len(z);add(det,pair(z,z,e,p))
            assert count==4*r*B
            add(lhs,det)
            assert not clean(lhs)
        # Count the same projected-bin positive bound independent of phase.
        bound=0
        for a in range(1-r,D):
            z=W(a,r); occ=Counter((ell[0]*m[0]+ell[1]*m[1])%p for _,_,m in z)
            bound+=sum(c*c for c in occ.values())
        assert bound<=2*M*B*r
    lhs=signedG(2*D);add(lhs,signedG(D),-1)
    assert clean(lhs)==clean(add(Counter(),near(D),D))
    return M


def receipt():
    rows,raw=rp.cofactor_replay(380)
    at=lambda n:F(rows[n][4],rows[n][2])
    for n,m in [(11,12),(11,41),(92,365),(97,181)]:
        q=at(n)*16**(m-n)
        for t in range(n+1,m+1):q+=F(rows[t][5],rows[t][2])*16**(m-t)
        assert (q-at(m))%1==0
    cases=[]
    for lo,hi,w in [(11,41,(1,1)),(92,365,(3,2))]:
        cohort=rp.rw.cohort(lo,hi,w);A,C=rp.coh.steps(cohort)
        N=[r[0] for r in cohort];primes=[p for p in range(5,2*N[-1]+1,2) if rp.tr.prime(p)]
        bs=[bisect_right(primes,2*n-1) for n in N];bs=[b-bs[0] for b in bs];D=max(bs)+1
        mn=min(n for r in cohort for n in r[:2]);p=next(p for p in range(max(5,mn),2*mn) if rp.tr.prime(p))
        distinct=projection_check(p,A,C)
        for gamma in [(0,0),rp.bank(A,C,1,2)[0]]:
            atoms=mark_atoms(cohort,at,gamma,1,p)
            for k in range(len(cohort)-1):
                for a in range(2):
                    m=atoms[2*k+a][2];n=atoms[2*(k+1)+a][2]
                    assert n==(m[0]*pow(16,A,p)%p,m[1]*pow(16,C,p)%p)
            blocks=[[] for _ in range(D)]
            for i,b in enumerate(bs):blocks[b]+=atoms[2*i:2*i+2]
            for ell in [(1,1),(pow(16,A,p),pow(16,C,p)),(1,2)]:
                M=sweep(blocks,p,ell,A,C,gamma,1)
                cases.append(dict(word=list(w), B=len(cohort), blocks=D,p=p,
                                  gamma=list(gamma),ell=list(ell), distinct_clock_direction=distinct,
                                  max_bin=M))
    # Common scalar periodic comparator on legal edges with no native source.
    cohort=rp.rw.cohort(92,365,(3,2));q=16**4-1
    xs=[(F(pow(16,N-1,q),q),F(pow(16,M-1,q),q)) for N,M,*_ in cohort]
    assert set(xs)=={(F(256,q),F(1,q))}
    return dict(parent="377ae4dc804fc3dcfc13545e847aa9354f558d75",
                authenticated_clocks=380, carry_bridges=4,
                cases=cases, comparator_fixed_phases=[str(x) for x in xs[0]])


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2))
