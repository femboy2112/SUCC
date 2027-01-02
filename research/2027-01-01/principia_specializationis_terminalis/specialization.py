"""Source-addressed first jets, residual color norms, and tensor differences.
The analytic comparison matrices use actual EC periods; these exact routines
never identify numerical period zero with a formal arithmetic zero.
"""
from fractions import Fraction as Q
from math import gcd
import hashlib,json

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def first_jet(r):
    if not isinstance(r,int) or r<=1: raise ValueError("integer rail r>1")
    # Value and derivative coefficient of log(r) for r**(-s) at s=r.
    a=Q(1,r**r)
    return {"address":r,"value":str(a),"d_ds_log_coefficient":str(-a),
            "negative_derivative":str(a)}

def red(x,m):
    x=Q(x)
    if gcd(x.denominator,m)!=1:raise ValueError("nonintegral residue")
    return x.numerator*pow(x.denominator,-1,m)%m

def content(v,m):
    """The image ideal of all independent colors Z/m in the declared slots."""
    return gcd(m,*(red(a,m) for a in v.values()))

def difference(a,b):
    return {p:a.get(p,Q(0))-b.get(p,Q(0)) for p in a.keys()|b.keys()
            if a.get(p,Q(0))!=b.get(p,Q(0))}

def projection(v,addresses):
    return {p:a for p,a in v.items() if p in addresses and a}

def val(a,p):
    a=Q(a)
    if not a:return None
    def count(n):
        n=abs(n);c=0
        while n%p==0:n//=p;c+=1
        return c
    return count(a.numerator)-count(a.denominator)

def min_val(v,p):
    values=[val(a,p) for a in v.values() if a]
    return min(values) if values else None

def norm_witness(v,p):
    """An actual single-address color attaining the maximum ell-adic norm."""
    nonzero=[(val(a,p),q) for q,a in v.items() if a]
    if not nonzero:return None
    return min(nonzero)

def select_response(i,j,k,l):
    """Full raw bitmask tensor of i g-paths,j xi-paths; k,l switch differences.
    g shift=1, xi shift=2; retain separately indexed slots.
    Bit 1=unlowered path; 0=lowered Tate loop. Actual source action from CHI.
    """
    words={(1<<(i+j))-1:1}
    for start,size,step,reps in [(0,i,1,k),(i,j,2,l)]:
        for _ in range(reps):
            out={}
            group=((1<<size)-1)<<start
            for mask,c in words.items():
                available=mask&group
                subset=available
                # (U^tensor-1): every nonempty subset is lowered, original omitted.
                while subset:
                    target=mask^subset
                    out[target]=out.get(target,0)+c*step**subset.bit_count()
                    subset=(subset-1)&available
            words={m:c for m,c in out.items() if c}
    return words

def gamma_forward(forcing,weights):
    """Fixed-clock primitive in any formal coefficient module."""
    if len(forcing)!=len(weights) or not weights:return []
    out=[];prev={}
    for n,a in enumerate(forcing):
        scale=weights[n]//weights[n-1] if n else 1
        if n and weights[n]%weights[n-1]:raise ValueError("not integral chain")
        row={s:scale*v for s,v in prev.items()}
        for s,v in a.items():row[s]=row.get(s,Q(0))+v
        prev={s:v for s,v in row.items() if v};out.append(prev)
    return out

def gamma_forcing(primitive,weights):
    if len(primitive)!=len(weights):raise ValueError("clock mismatch")
    return [difference(v,{s:(weights[n]//weights[n-1])*a for s,a in primitive[n-1].items()} if n else {})
            for n,v in enumerate(primitive)]
