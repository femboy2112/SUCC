"""Native copy-index CUCC fibres. All receipts use exact integer/Fraction data.

No pi digit lookup, no fitted selection, no normality assumption.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import importlib.util
import json

_file = Path(__file__).resolve().parents[1] / "principia_horologii_polorum/probe.py"
_spec = importlib.util.spec_from_file_location("copy_poles", _file)
poles = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(poles)
front = poles.front


def window(qs, M, K=None):
    """Literal complete residue chart over distinct even-depth source waves."""
    ps = []
    for q in qs:
        f = front.factor(q)
        if len(f) != 1:
            raise ValueError("not prime power")
        p, s = next(iter(f.items()))
        if p == 2 or s % 2:
            raise ValueError("need odd-prime even depth")
        ps.append(p)
    if not qs or len(set(ps)) != len(ps) or M % 16:
        raise ValueError("invalid bank or base clock")
    if any(pow(16, M, p) != 1 for p in ps):
        raise ValueError("unpaid periods")
    if K is None:
        K = ((max(map(front.birth, qs)) + M - 1)//M)*M
    if K % M or K < max(map(front.birth, qs)):
        raise ValueError("window precedes birth or off clock")
    steps = [gcd(q, pow(16, M, q)-1) for q in qs]
    periods = [q//s for q,s in zip(qs,steps)]
    L = prod(periods)
    assert lcm(*periods) == L
    return K, K+M*L, tuple(steps), tuple(periods)


def wave_labels(qs, n):
    return tuple(int(q*front.birth_wave(n,q)) for q in qs)


def verify_cosets(qs, M, K=None):
    """Full product counts separately at EVERY residue of M."""
    K,N,steps,periods = window(qs,M,K)
    L = prod(periods)
    for a in range(M):
        observed = Counter(wave_labels(qs,n) for n in range(K+a,N,M))
        first = wave_labels(qs,K+a)
        expected = set(product(*(range(u%s,q,s) for u,q,s in zip(first,qs,steps))))
        assert len(expected) == L and observed == Counter({u:1 for u in expected})
    return (K,N),steps,periods


def chart_orthogonality(qs,M,h):
    """Certificate by exact coset counts for character orthogonality.

    A block of all time residues includes all distinct p-power cosets.
    If every length > |h|, means and off-diagonal inner products are 0.
    Never approximate complex roots numerically.
    """
    (K,N),steps,periods = verify_cosets(qs,M)
    if h == 0 or any(h % d == 0 for d in periods):
        raise ValueError("character not primitive to this chart aperture")
    return dict(window=[K,N],periods=list(periods),steps=list(steps),
                mean_zero=len(qs),orthogonal_pairs=len(qs)*(len(qs)-1)//2)


def copies(n,qs,groups,y):
    """Retain chronologic n and all index labels. Total weight exactly one."""
    if any(not g for g in groups) or len({i for g in groups for i in g}) != sum(map(len,groups)):
        raise ValueError("groups must be nonempty and index-disjoint")
    if any(i < 0 or i >= len(qs) for g in groups for i in g):
        raise ValueError("invalid index")
    mass = Q(1,prod(map(len,groups)))
    labels = wave_labels(qs,n)
    y = Q(y)%1
    for idx in product(*groups):
        waves = tuple(Q(labels[i],qs[i]) for i in idx)
        residue = (y-sum(waves,Q()))%1
        yield n,idx,waves,residue,mass


def forget_last(record):
    n,I,W,V,mass = record
    if not I:
        raise ValueError("no wave to fold")
    return n,I[:-1],W[:-1],(V+W[-1])%1,mass


def exact_joint_controls(q,d,y_counts):
    """Uniform finite grid wave slots, with arbitrary endpoint multiplicity.

    Return full and proper marginal counts without roots or floating point.
    """
    if q <= 1 or d <= 0 or not y_counts or any(
            a not in range(q) or type(c) is not int or c <= 0 for a,c in y_counts.items()):
        raise ValueError("invalid grid")
    full = Counter()
    for W in product(range(q),repeat=d):
        for y,count in y_counts.items():
            V=(y-sum(W))%q
            full[W+(V,)]+=count
    marginals=[]
    for j in range(d+1):
        m=Counter()
        for labels,count in full.items():
            m[labels[:j]+labels[j+1:]]+=count
        marginals.append(m)
    # Quotient by diagonal sum recovers endpoint distribution times q**d.
    quotient=Counter()
    for labels,count in full.items():
        quotient[sum(labels)%q]+=count
    assert quotient == Counter({y:c*q**d for y,c in y_counts.items()})
    return full,marginals,quotient


def finite_mass_audit(N, maps):
    """One weight per source per copy; audit inside-window debt and collision."""
    dest=Counter()
    outside=0
    for f in maps:
        for n in range(N):
            m=f(n)
            if 0<=m<N:
                dest[m]+=1
            else:
                outside+=1
    return dict(source_sheets=N*len(maps),inside=sum(dest.values()),
                outside=outside,duplicate_arrivals=sum(max(c-1,0) for c in dest.values()),
                uncovered=N-len(dest))


def stage_plan(old_bank, groups, width, min_period):
    """Construct a stage on actual distinct primes; no materialization of huge windows.

    Groups*width fresh prime powers; each beyond old depth and small mesh.
    """
    if min(groups,width,min_period)<1:
        raise ValueError("invalid stage")
    ps=[]
    p=3
    while len(ps)<groups*width:
        if front.factor(p)=={p:1}:
            ps.append(p)
        p+=2
    M=lcm(poles.bank_period(old_bank),*(front.order16(p) for p in ps))
    qs=[]
    for p in ps:
        v=0
        # v_p(16^M-1) without forming 16^M as an integer.
        pp=p
        while pow(16,M,pp)==1:
            v+=1
            pp*=p
        s=max(2,1+max((e for pp,e in old_bank if pp==p),default=0),v+1)
        s+=s%2
        while p**(s-v)<min_period:
            s+=2
        qs.append(p**s)
    K,N,steps,periods=window(tuple(qs),M)
    return dict(qs=tuple(qs),M=M,K=K,length=N-K,
                steps=steps,periods=periods,
                groups=tuple(tuple(range(j*width,(j+1)*width)) for j in range(groups)))


def diagnostic():
    charts=[]
    for qs,M in (((9,25),16),((81,25,49),48)):
        r=chart_orthogonality(qs,M,1)
        r.update(qs=list(qs),M=M)
        charts.append(r)
    qs=(9,25)
    K,N,_,_=window(qs,16)
    U,_=front.native(N)
    records=0
    for n in range(K,N):
        y=(U[n]/16)%1
        rows=list(copies(n,qs,((0,1),),y))
        assert sum(r[-1] for r in rows)==1
        for _,_,W,V,_ in rows:
            assert (sum(W,Q())+V)%1==y
            records+=1
    q,d=5,3
    controls={}
    for name,y in (("uniform",{a:1 for a in range(q)}),("collapsed",{0:q}),
                   ("biased",{0:3,1:2})):
        full,marginal,total=exact_joint_controls(q,d,y)
        controls[name]=dict(full_support=len(full),proper_support=[len(m) for m in marginal],
                            proper_counts=[sorted(set(m.values())) for m in marginal],
                            endpoint_counts=dict(sorted(total.items())))
    plan=stage_plan(((3,1),(5,1)),2,2,6)
    return dict(charts=charts,native_ticks=N-K,native_copy_rows=records,
                controls=controls,finite_duplication=finite_mass_audit(100,
                    (lambda n:2*n,lambda n:2*n+1)),
                example_stage=plan)


if __name__=="__main__":
    print(json.dumps(diagnostic(),sort_keys=True,indent=2))
