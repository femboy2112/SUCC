"""Exact observable-carry projections, prime Ward form and causal Brier ledger.

All distributions here are empirical counts of the SAME marked occurrences.
Prequential forecasts use only earlier outcomes in their declared reveal order.
No claim of randomness, normality, or exhaustion of arbitrary predictors.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F

from observational_succ.talisman_memory import lag_deletion, digits

K=16
BASE=F(15,16)


def _check(labels,ys):
    if not labels or len(labels)!=len(ys) or any(type(e) is not int or not 0<=e<K for e in ys):
        raise ValueError("invalid marked outcomes")


def counts(labels,ys):
    _check(labels,ys)
    C=defaultdict(Counter)
    for w,e in zip(labels,ys):C[w][e]+=1
    return C


def _mass(c):return sum(c.values())
def _sq(c):return sum(v*v for v in c.values())


def quadratic(labels,ys):
    """||E[Y-u|labels]||², counting-measure L²."""
    C=counts(labels,ys)
    return sum((F(_sq(c),_mass(c)) for c in C.values()),F(0))/len(ys)-F(1,K)


@dataclass(frozen=True)
class Gain:
    coarse:F
    refined:F
    gain:F
    residual:F


def refinement_gain(parent,child,ys):
    """Exact squared projection release on actual nested partitions."""
    _check(parent,ys);_check(child,ys)
    if len(parent)!=len(child):raise ValueError("wrong chronology")
    seen={}
    for a,b in zip(parent,child):
        if b in seen and seen[b]!=a:raise ValueError("not a refinement")
        seen[b]=a
    C=counts(parent,ys);D=counts(child,ys);g=F(0)
    for b,c in D.items():
        a=C[seen[b]];n=_mass(c);m=_mass(a)
        g+=n*sum((F(c[e],n)-F(a[e],m))**2 for e in range(K))
    g/=len(ys)
    p=quadratic(parent,ys);q=quadratic(child,ys)
    assert q-p==g and 0<=p<=q<=BASE
    return Gain(p,q,g,BASE-q)


@dataclass(frozen=True)
class PrimeWard:
    quadratic:F
    signed_pair:F
    primary_subtraction:F
    self_restoration:F
    epsilon:F
    direct_pair:F|None


def prime_ward(o,labels,ys,weights,*,direct=False):
    """Exact signed bank pair form + positive primary subfiber energy.

    Do NOT assume signed_pair is positive semidefinite.
    Integer weights here are finite probe weights.
    """
    if len(labels)!=o.N:raise ValueError("wrong bank chronology")
    C=counts(labels,ys);N=o.N
    missing=lag_deletion(o,weights);W=sum(weights)
    sizes={p:_mass(c) for p,c in C.items()}
    q=quadratic(labels,ys)
    diagonal=BASE*len(C)/N
    sub=F(0)
    for port,w in zip(o.ports,weights):
        D=counts(tuple((p,n%port.order) for p,n in zip(labels,range(o.start,o.end+1))),ys)
        sub+=F(w,W*N)*sum((F(16*_sq(c)-_mass(c)**2,16*sizes[p]) for (p,_),c in D.items()),F(0))
    eps=F(max(missing[1:],default=0),W)
    signed=q-sub+diagonal
    assert 0<=sub<=diagonal+BASE*eps
    assert -BASE*eps<=signed-q<=diagonal
    brute=None
    if direct:
        groups=defaultdict(list)
        for i,(p,e) in enumerate(zip(labels,ys)):groups[p].append((i,e))
        brute=F(0)
        for p,visits in groups.items():
            numer=len(visits)*W*(K-1)  # self-restored diagonals
            for j,(a,e) in enumerate(visits):
                for b,f in visits[j+1:]:
                    numer+=2*(W-missing[b-a])*(K*int(e==f)-1)
            brute+=F(numer,K*N*W*len(visits))
        assert brute==signed
    return PrimeWard(q,signed,sub,diagonal,eps,brute)


@dataclass(frozen=True)
class Prequential:
    empirical_bias:F
    cumulative_loss:F
    hindsight_loss:F
    exact_regret:F
    upper_regret:F
    online_advantage:F
    forecasts:tuple[tuple[F,...],...]
    losses:tuple[F,...]


def prequential(labels,ys):
    """Forecast from prior outcomes only, then score, then update.

    Uniform for a new context. Exact Welford/conditional variance ledger.
    The function does not itself certify that labels are causally observable;
    that is established on the completed chronology, not for arbitrary labels.
    """
    _check(labels,ys)
    C=defaultdict(Counter);sizes=Counter();squares=Counter()
    scores=[];forecasts=[];regret=F(0)
    for w,e in zip(labels,ys):
        c=C[w];m=sizes[w]
        p=tuple(F(c[k],m) for k in range(K)) if m else (F(1,K),)*K
        loss=1-2*p[e]+sum(x*x for x in p)
        if m:assert loss==1-2*F(c[e],m)+F(squares[w],m*m)
        else:assert loss==BASE
        scores.append(loss);forecasts.append(p)
        regret+=loss/(m+1)
        squares[w]+=2*c[e]+1;c[e]+=1;sizes[w]+=1
    Q=quadratic(labels,ys);N=len(ys)
    static=N*(BASE-Q)
    cum=sum(scores,F(0))
    upper=sum((BASE+2*sum((F(1,k) for k in range(2,c+1)),F(0))
               for c in sizes.values()),F(0))
    assert cum-static==regret and 0<=regret<=upper
    return Prequential(Q,cum,static,regret,upper,BASE-cum/N,tuple(forecasts),tuple(scores))


def ladder(words,d):
    if d<1 or not words or any(type(w) is not int or not 0<=w<K**d for w in words):
        raise ValueError("invalid word history")
    for j in range(d):
        yield (tuple(w//K**(d-j) for w in words),
               tuple(w//K**(d-j-1)%K for w in words))


@dataclass(frozen=True)
class Transport:
    before:tuple[F,...]
    after:tuple[F,...]
    marked:tuple[F,...]
    before_gain:tuple[F,...]
    after_gain:tuple[F,...]


def seam_transport(before,after,transcript,d):
    """Exact conditioned, coordinatewise digit translation on same starts.

    Validate that each transcript determines the full translation; compare
    to unconditioned quadratic projections, not just total word entropy.
    """
    if not len(before)==len(after)==len(transcript) or not before:
        raise ValueError("wrong seam chronology")
    shifts={}
    for a,b,t in zip(before,after,transcript):
        s=tuple((y-x)%K for x,y in zip(digits(a,d),digits(b,d)))
        if t in shifts and shifts[t]!=s:raise ValueError("transcript does not pay translation")
        shifts[t]=s
    A=[];B=[];M=[];G=[];H=[]
    for (wa,ea),(wb,eb) in zip(ladder(before,d),ladder(after,d)):
        g=refinement_gain(wa,tuple(zip(wa,transcript)),ea)
        h=refinement_gain(wb,tuple(zip(wb,transcript)),eb)
        assert g.refined==h.refined
        A.append(g.coarse);B.append(h.coarse);M.append(g.refined)
        G.append(g.gain);H.append(h.gain)
    assert sum(A)-sum(B)==sum(H)-sum(G)
    return Transport(tuple(A),tuple(B),tuple(M),tuple(G),tuple(H))


def check_chronological_words(words,d):
    """Exact adjacent true-digit overlap, necessary for reveal-time claim.

    Authenticity/completion are supplied separately by MT-03.
    """
    if d<1 or not words or any(not 0<=w<K**d for w in words):raise ValueError("invalid words")
    M=K**(d-1)
    return all(a%M==b//K for a,b in zip(words,words[1:]))

def hot_word_lower(words,d):
    """Direct lower bound from a persistent word fiber, no entropy fit."""
    rows=tuple(ladder(words,d))
    alpha=F(max(Counter(words).values()),len(words))
    bound=max(F(0),BASE*alpha-2*(1-alpha)/d)
    actual=sum(quadratic(w,e) for w,e in rows)/d
    assert actual>=bound
    return alpha,bound,actual


def suffix_guard(words,d):
    """Quadratic near-monotonicity along a true consecutive digit stream."""
    if not check_chronological_words(words,d):raise ValueError("not a sewn digit stream")
    rows=tuple(ladder(words,d));qs=tuple(quadratic(w,e) for w,e in rows)
    N=len(words)
    for k,(w,e) in enumerate(rows):
        for j in range(k):
            suffix=tuple(x%K**j for x in w)
            G=refinement_gain(suffix,w,e)
            assert G.coarse>=qs[j]-F(2*(k-j),N)
            assert G.refined==qs[k]
    return qs
