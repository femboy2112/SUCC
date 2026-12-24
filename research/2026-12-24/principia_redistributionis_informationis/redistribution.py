"""Exact BBP two-sided completion and hostile near-source controls.

No digit-generation randomness, numerical approximations or normality inference.
The rival is explicitly NOT the authentic four-pole source.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import floor

B=16

def natural(x,minimum=0):
    if type(x) is not int or x<minimum: raise ValueError("chronological index")
    return x

@lru_cache(None)
def force(j):
    natural(j,1)
    s=8*j-7
    return Q(6,s*(s+3))+Q(4,s*(s+4))+Q(5,s*(s+5))

@lru_cache(None)
def accrued(n):
    natural(n)
    return sum((force(j)/B**j for j in range(1,n+1)),Q())

@lru_cache(None)
def tail_partial(n,J):
    natural(n);natural(J,n)
    return sum((force(j)/B**(j-n) for j in range(n+1,J+1)),Q())

@lru_cache(None)
def terminal_bound(J):
    natural(J)
    return force(J+1)/(B-1)

def tail_box(n,J):
    t=tail_partial(n,J)
    return t,t+terminal_bound(J)/B**(J-n)

def completion_box(n,J):
    u=B**n*accrued(n)
    a,b=tail_box(n,J)
    return u+a,u+b

def branch(n,J,z):
    """Projected two-sided history given a finite terminal hypothesis z."""
    natural(n);natural(J,n)
    if not isinstance(z,(Q,int)) or not 0<=z<=terminal_bound(J):
        raise ValueError("terminal hypothesis outside source bound")
    return B**n*accrued(n),tail_partial(n,J)+z/B**(J-n)

def back(n,J,z):
    natural(n);natural(J,n)
    z=Q(z)
    for j in range(J,n,-1):
        z=(z+force(j))/B
    return z

def carry_certificate(n,J):
    """Full chronological row with certified completed deck and signed carry."""
    u=B**n*accrued(n)
    lo,hi=completion_box(n,J)
    if floor(lo)!=floor(hi):return None
    q=floor(lo)
    return {"n":n,"J":J,"U":str(u),"T_lo":str(lo-u),"T_hi":str(hi-u),
            "raw_deck":floor(u),"completed_deck":q,"carry":q-floor(u)}

def digit_certificate(n,J):
    a=carry_certificate(n,J);b=carry_certificate(n+1,J)
    if a is None or b is None:return None
    raw=b["raw_deck"]-B*a["raw_deck"]
    d=b["completed_deck"]-B*a["completed_deck"]
    assert d==raw+b["carry"]-B*a["carry"] and 0<=d<B
    return {"left":a,"right":b,"raw_digit_lift":raw,"digit":d}

def allocation(n,J):
    """Normalized labeled source mass: known past, known future, unknown bound."""
    a=accrued(n)
    f=tail_partial(n,J)/B**n
    return a,f,terminal_bound(J)/B**J

def residual_check(n,J,guess):
    """Exact signed residual transport on arbitrary finite guessed tails."""
    natural(n);natural(J,n)
    if len(guess)!=J-n+1:raise ValueError("missing guessed tail")
    vals=list(map(Q,guess))
    errors=[vals[i+1]-B*vals[i]+force(n+i+1) for i in range(J-n)]
    rhs=vals[-1]/B**(J-n)-sum((e/B**(j+1) for j,e in enumerate(errors)),Q())
    # Compare against true source truncated at J, not a rounded real.
    assert vals[0]-tail_partial(n,J)==rhs
    return errors,rhs

@lru_cache(None)
def gap(j):
    natural(j,1)
    return force(j)-force(j+1)

@lru_cache(None)
def tolerance(i):
    natural(i,2)
    return min(force(i+1),gap(i-1),gap(i),gap(i+1))/(100*2**(i*i))

@lru_cache(None)
def rival_tail(i):
    """Rational tail witness with error < tolerance(i); zero assumption forbidden."""
    natural(i,2)
    J=i
    eps=tolerance(i)
    while terminal_bound(J)/B**(J-i)>=eps:
        J+=1
    lo,hi=tail_box(i,J)
    return lo,J,hi-lo

def rival_force(j,N):
    natural(N,2);natural(j,1)
    if j<=N:return force(j)
    a,_,_=rival_tail(j-1)
    b,_,_=rival_tail(j)
    return B*a-b

def rival_total(N):
    natural(N,2)
    return accrued(N)+rival_tail(N)[0]/B**N

def rival_receipt(N,last):
    natural(N,2);natural(last,N+2)
    alpha=rival_total(N)
    rows=[]
    for j in range(N+1,last+1):
        f=rival_force(j,N)
        e=abs(f-force(j))
        a,J,bound=rival_tail(j)
        prev,JP,ep=rival_tail(j-1)
        assert f>0 and rival_force(j-1,N)>f
        assert e< B*ep+bound and e < force(j)/2
        assert accrued(N)+sum((rival_force(i,N)/B**i for i in range(N+1,j+1)),Q())+a/B**j==alpha
        rows.append(dict(j=j,source=str(force(j)),rival=str(f),error=str(e),
                         truncation=J,previous_truncation=JP,terminal_bound=str(bound),
                         previous_bound=str(ep),tail=str(a)))
    return {"N":N,"last":last,"rational_total":str(alpha),"rows":rows}

def predictive_debt(words,succ,fucc,alphabet):
    """Exact quadratic posterior update decomposition; no stochastic pi model."""
    from collections import Counter,defaultdict
    if type(alphabet) is not int or alphabet<1 or not words or len(words)!=len(succ) or len(words)!=len(fucc):
        raise ValueError("joint report population")
    if any(type(w) is not int or not 0<=w<alphabet for w in words):raise ValueError("word")
    N=len(words);root=Counter(words);s=defaultdict(Counter);f=defaultdict(Counter)
    joint=defaultdict(Counter)
    for w,a,b in zip(words,succ,fucc):
        s[a][w]+=1;f[b][w]+=1;joint[a,b][w]+=1
    def law(c):
        q=sum(c.values())
        return {w:Q(c[w],q) for w in root}
    def sq(a,b):return sum(((a[w]-b[w])**2 for w in root),Q())
    p=law(root)
    sl={a:law(c) for a,c in s.items()}
    fl={a:law(c) for a,c in f.items()}
    jl={a:law(c) for a,c in joint.items()}
    v_s=sum((Q(sum(c.values()),N)*sq(sl[a],p) for a,c in s.items()),Q())
    v_f=sum((Q(sum(c.values()),N)*sq(fl[a],p) for a,c in f.items()),Q())
    v_fs=sum((Q(sum(c.values()),N)*sq(jl[a,b],sl[a]) for (a,b),c in joint.items()),Q())
    v_sf=sum((Q(sum(c.values()),N)*sq(jl[a,b],fl[b]) for (a,b),c in joint.items()),Q())
    v_joint=sum((Q(sum(c.values()),N)*sq(jl[a],p) for a,c in joint.items()),Q())
    assert v_s+v_fs==v_f+v_sf==v_joint
    return v_s,v_f,v_fs,v_sf,v_joint

def exact_deck_control(U,T,r):
    """One-step rational control, not assumed to be a native path."""
    U,T,r=map(Q,(U,T,r))
    U1=B*U+r;T1=B*T-r
    if not (0<=T<1 and 0<=T1<1):raise ValueError("tail must fit one deck")
    c=floor(U+T)-floor(U);c1=floor(U1+T1)-floor(U1)
    raw=floor(U1)-B*floor(U)
    digit=floor(U1+T1)-B*floor(U+T)
    assert c in (0,1) and c1 in (0,1) and digit==raw+c1-B*c and 0<=digit<B
    return c,c1,raw,digit
