"""Native future Gamma and strict causal coding certificates; stdlib only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, factorial, log, prod
from pathlib import Path
import importlib.util
import json

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("dissipationis_probe", HERE/"dissipationis_probe.py")
DC = importlib.util.module_from_spec(spec)
spec.loader.exec_module(DC)


def labels(z, start, n, j):
    if not 0 <= j <= start or n < 1 or start+n > len(z):
        raise ValueError("invalid endpoint bank")
    return [tuple(z[t-j:t]) for t in range(start,start+n)]


def onehot(a, b):
    if not 0 <= a < b:
        raise ValueError("illegal clipped symbol")
    return tuple(F(int(i==a))-F(1,b) for i in range(b))


def gamma_rows(z, start, n, L, b=16):
    """Finite centered target; separately return exact unknown-tail norm cap."""
    if L<1 or start<0 or n<1 or start+n+L-1>len(z):
        raise ValueError("future labels not yet available")
    weights=[(b-1)*b**(L-1-l) for l in range(L)]
    den=b**L
    rows=[]
    for t in range(start,start+n):
        w=[0]*b
        for l,a in enumerate(z[t:t+L]):
            if not 0<=a<b:
                raise ValueError("illegal symbol")
            w[a]+=weights[l]
        rows.append(tuple(F(b*x-(den-1),b*den) for x in w))
    return rows,F(1,den)


def project(labs, rows):
    if len(labs)!=len(rows) or not labs:
        raise ValueError("nonempty same bank required")
    sums={}; counts=Counter(labs)
    for c,v in zip(labs,rows):
        if c not in sums:
            sums[c]=list(v)
        else:
            sums[c]=[a+b for a,b in zip(sums[c],v)]
    means={c:tuple(a/counts[c] for a in v) for c,v in sums.items()}
    return [means[c] for c in labs]


def energy(labs, rows):
    """Exact row-weighted conditional energy; sparse cell accumulation."""
    p=project(labs,rows)
    return sum((sum(a*a for a in v) for v in p),F(0))/len(p)


def forecast_rows(z,start,n,j,b=16):
    """Return pre-reveal probabilities, target, context, empty flag."""
    table=defaultdict(Counter)
    for t,c in zip(range(start,start+n),labels(z,start,n,j)):
        hist=table[c]; m=sum(hist.values())
        yield tuple(F(hist[a]+1,m+b) for a in range(b)),z[t],c,m==0
        hist[z[t]]+=1


def counts(z,start,n,j):
    h=defaultdict(Counter)
    for t,c in zip(range(start,start+n),labels(z,start,n,j)):
        h[c][z[t]]+=1
    return h


def grouped_capital(h,b=16):
    N=sum(sum(c.values()) for c in h.values())
    return F(b**N*prod(factorial(b-1)*prod(factorial(v) for v in c.values())
                       for c in h.values()),
             prod(factorial(sum(c.values())+b-1) for c in h.values()))


def empirical_mle_capital(h,b=16):
    """Exact maximum reference likelihood ratio, 0^0 omitted."""
    N=sum(sum(c.values()) for c in h.values())
    return F(b**N*prod(v**v for c in h.values() for v in c.values()),
             prod(sum(c.values())**sum(c.values()) for c in h.values()))


def capacity(h,b=16):
    return prod(comb(sum(c.values())+b-1,b-1) for c in h.values())


def native_fractional(n):
    """Independent full rational recurrence, preserving all raw wraps."""
    u=[F(0)]; raw=[]
    for t in range(n):
        v=16*u[-1]+DC.r(t+1)
        a=v.__floor__()
        raw.append(a)
        u.append(v-a)
    return u,raw


def native_terminal(u,raw,t,L):
    return u[t+L]/16**L+sum((F(raw[t+l],16**(l+1))-
                              DC.r(t+l+1)/16**(l+1) for l in range(L)),F(0))


def completed_carries(u, raw, n, initial_terms=4):
    """Exact positive-tail certificates for ε; never choose ambiguous bit."""
    out=[]
    for t in range(n+1):
        K=initial_terms
        while True:
            lo=u[t]+sum((DC.r(t+l)/16**l for l in range(1,K+1)),F(0))
            hi=lo+F(1,16**K*(8*(t+K)+1)**2)
            if lo.__floor__()==hi.__floor__():
                out.append(lo.__floor__())
                break
            K*=2
            if K>128:
                raise ArithmeticError("unresolved floor")
    for t in range(n):
        a=raw[t]+out[t+1]-16*out[t]
        assert 0<=a<16 and (raw[t]==16)==(out[t]==1 and out[t+1]==0)
    return out


def debruijn(b,d):
    """Deterministic cyclic de Bruijn word by necklace recursion."""
    if b<2 or d<1:
        raise ValueError("invalid cycle")
    a=[0]*(b*d+1); out=[]
    def rec(t,p):
        if t>d:
            if d%p==0:
                out.extend(a[1:p+1])
        else:
            a[t]=a[t-p];rec(t+1,p)
            for j in range(a[t-p]+1,b):
                a[t]=j;rec(t+1,t)
    rec(1,1)
    return out


def report(z,B,J,L=8,b=16):
    labs=labels(z,B,B,J)
    rows,tail=gamma_rows(z,B,B,L,b)
    DG=energy(labs,rows)
    D=energy(labs,[onehot(a,b) for a in z[B:2*B]])
    h=counts(z,B,B,J)
    K=grouped_capital(h,b); M=empirical_mle_capital(h,b); R=capacity(h,b)
    assert K<=M<=K*R
    return {"B":B,"J":J,"nonempty_contexts":len(h),
            "D":str(D),"gamma_truncated_D":str(DG),
            "gamma_tail_norm":str(tail),
            "log_capital_per_row_approx":round((log(K.numerator)-log(K.denominator))/B,9),
            "log_capacity_per_row_approx":round(log(R)/B,9),
            "entropy_defect_approx":round((log(M.numerator)-log(M.denominator))/B,9)}


def receipt():
    L=8; raw=DC.raw_digits(2*2048+L+1); z=[a%16 for a in raw]
    u,q=native_fractional(192)
    assert q==raw[:192]
    eps=completed_carries(u,q,192)
    assert all(native_terminal(u,q,t,8)==u[t] for t in range(185))
    cycle=debruijn(16,2); tape=cycle*4
    return {"source":"exact four-pole critical 17-primary transducer, no external digits",
            "independent_prefix":{"ticks":192,"terminal_checks":185,
                "certified_active_bits":sum(eps),"raw_16_edges":q.count(16)},
            "shells":[report(z,B,J,L) for B in (128,512,2048) for J in (0,1,2,3)],
            "controls":{"constant":report([7]*110,B=48,J=2,L=L),
                "debruijn_shallow":report(tape,256,1,L),
                "debruijn_deep":report(tape,256,2,L)},
            "scope":"exact energies and likelihood brackets; log displays approximate; no asymptotic inference"}


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
