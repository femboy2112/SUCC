"""Exact recursive totient addresses and marked switching compiler."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from math import prod,gcd
import gzip, hashlib,json

ROOT=Path(__file__).resolve().parent
spec=spec_from_file_location("tg_ga",ROOT.parent/"principia_gradationis_arithmeticae"/"probe.py")
GA=module_from_spec(spec);spec.loader.exec_module(GA)
factor=GA.factor
vp=GA.vp
chi4=GA.chi4

@lru_cache(None)
def tree(p):
    if p<=2 or factor(p)!={p:1}:raise ValueError("odd prime")
    a=dict(factor(p-1))
    return a.pop(2,0),tuple((tree(q),e) for q,e in sorted(a.items()))

def untree(t):
    nu,ch=t
    if type(nu)!=int or nu<1:raise ValueError("dyadic depth")
    qs=[(untree(q),e) for q,e in ch]
    if any(type(e)!=int or e<1 for q,e in qs) or [q for q,e in qs]!=sorted(set(q for q,e in qs)):raise ValueError("noncanonical children")
    p=1+2**nu*prod(q**e for q,e in qs)
    if factor(p)!={p:1}:raise ValueError("composite")
    return p

@lru_cache(None)
def prime_f(p):
    f=Counter({p:1})
    for q,e in factor(p-1).items():
        if q!=2:
            for k,v in prime_f(q):f[k]+=e*v
    return tuple(sorted(f.items()))

def pack(h,f):
    return h,tuple(sorted((p,e) for p,e in f.items() if e))

def address_factors(a):
    f=Counter()
    for p,e in a.items():
        if p!=2:
            for q,k in prime_f(p):f[q]+=e*k
    return pack(a.get(2,0)+sum(vp(p-1,2)*e for p,e in f.items()),f)

@lru_cache(None)
def addr(n):
    if n<1:raise ValueError("positive integer")
    return address_factors(factor(n))

def decode(A):
    H,items=A; f=dict(items)
    if type(H)!=int or H<0 or len(f)!=len(items) or tuple(sorted(items))!=items or any(p<3 or factor(p)!={p:1} or type(e)!=int or e<=0 for p,e in items):raise ValueError("invalid address")
    a=Counter(f)
    a[2]=H
    for p,e in items:
        for q,k in factor(p-1).items():a[q]-=e*k
    if any(e<0 for e in a.values()):raise ValueError("negative original occupation")
    return prod(p**e for p,e in a.items())

def add(A,B,sign=1):
    f=Counter(dict(A[1]))
    for p,e in B[1]:f[p]+=sign*e
    return pack(A[0]+sign*B[0],f)

def scale(h,f):return pack(h,f)
def sub(A,B):return add(A,B,-1)

def firing(n,reverse=False):
    # One-token-at-a-time independent schedule, retains emitted multiplicities.
    a=Counter(factor(n));f=Counter()
    while (odd:=[p for p,e in a.items() if p!=2 and e>0]):
        p=(max if reverse else min)(odd);a[p]-=1;f[p]+=1
        a.update(factor(p-1))
    return pack(a[2],f)

def phi(n):
    return prod((p-1)*p**(e-1) for p,e in factor(n).items())

def phi_steps(n):
    h=0
    while n>1:n=phi(n);h+=1
    return h

def euler_bounds(A,M):
    h,items=A
    lo=sum((F(e,m*p**m) for p,e in items for m in range(1,M+1)),F(0))
    return lo,lo+F(h,2*(M+1)*3**M)

def log_bounds(n,M=20):
    # Independent atanh expansion for n reduced to [1,2), plus log 2.
    def unit(x):
        z=(x-1)/(x+1)
        lo=2*sum((z**(2*k+1)/ (2*k+1) for k in range(M)),F(0))
        return lo,lo+2*z**(2*M+1)/((2*M+1)*(1-z*z))
    b=n.bit_length()-1
    l,u=unit(F(n,2**b));a,c=unit(F(2))
    return l+b*a,u+b*c

def T(n):
    a=vp(3*n+1,2);return (3*n+1)//2**a,a

def center(n):
    if n<=1 or n%2==0:raise ValueError("root-free odd")
    return addr(n-chi4(n))

def step(n):
    y,a=T(n)
    if y==1:return {"n":n,"y":y,"a":a,"root":True}
    s=chi4(n);delta=1+3*s-2**a*s
    inherited=y-s; raw=3*(n-s)
    assert 2**a*inherited==raw+delta
    K=sub(addr(raw+delta),addr(raw))
    S=sub(center(y),addr(inherited))
    rail=(1-a,((3,1),))
    assert sub(center(y),center(n))==add(add(rail,K),S)
    if delta==0:assert K==(0,())
    if s!=chi4(y):
        x,z=inherited,y-chi4(y)
        assert gcd(x,z)==2
        x//=2**vp(x,2);z//=2**vp(z,2)
        assert gcd(x,z)==1
        assert GA.jacobi(x,z)*GA.jacobi(z,x)==(-1)**(GA.deg(x)*GA.deg(z))
    return {"n":n,"y":y,"a":a,"s":s,"delta":delta,"K":K,"S":S,"before":center(n),"after":center(y)}

def compose(b,a):
    l,c,d=b;m,k,e=a
    return l*m,l*k+c*e,d*e

def macro(n):
    if n<=1 or n%2==0:raise ValueError("root-free odd")
    r=vp(n+1,2)-1 if chi4(n)==-1 else 0
    y=(3**r*(n+1))//2**r-1
    assert chi4(y)==1
    d=vp(y-1,2)-1;h=d//2;v=(y-1)//2**(d+1)
    w=1+2**(d+1-2*h)*3**h*v
    affine=compose((3**h,4**h-3**h,4**h),(3**r,3**r-2**r,2**r))
    if d%2:
        c=3**h*v; actual,k=T(w)
        assert T(c)[0]==actual and k==2+T(c)[1]
        mode="capture"; endpoint=c; a=r+2*h+k; count=r+h+1
        affine=compose((3,1,2**k),affine)
    else:
        mode="return";endpoint=actual=w;k=0;a=r+2*h;count=r+h
        assert chi4(w)==-1
    L,C,D=affine
    assert L*n+C==D*actual and D==2**a
    return dict(n=n,r=r,y=y,d=d,h=h,v=v,w=w,mode=mode,endpoint=endpoint,actual=actual,a=a,count=count,deep=k,affine=affine)

def invert(record):
    r,d,h,z=map(record.get,("r","d","h","endpoint"))
    if min(r,h)<0 or d<1 or h!=d//2:raise ValueError("marks")
    if record["mode"]=="return" and d%2==0:
        y=1+F(4**h*(z-1),3**h)
    elif record["mode"]=="capture" and d%2==1:
        y=1+F(4**(h+1)*z,3**h)
    else:raise ValueError("mode")
    n=2**r*(y+1)/3**r-1
    if n.denominator!=1 or n<=1 or int(n)%2==0 or macro(int(n))!=record:raise ValueError("inconsistent record")
    return int(n)

def audit_macro(n):
    m=macro(n);r,d,h,v,y,z=map(m.get,("r","d","h","v","y","endpoint"))
    S1=sub(center(y),addr(y+1)) if r else (0,())
    if m["mode"]=="return":
        S2=sub(center(z),addr(z-1))
        assert sub(center(z),center(n))==add(add(S1,pack(-h,{3:r+h})),S2)
        target=center(z)
    else:
        S2=(0,());target=addr(z)
        assert sub(target,center(n))==add(S1,pack(-h-2,{3:r+h}))
    gate=None
    if r:
        u=(n+1)//2**(r+1);M=3**r*u
        assert gcd(M,v)==1 and v%3
        coeff=3**(r+h)-2**(r+d+(d%2)); const=2**d-3**h
        power=d-1 if d%2==0 else d
        assert (z-n)*2**power==coeff*u+const
        assert coeff!=0
        if coeff>0:assert z>n
        else:assert z<=n and (z<n)==(u*(-coeff)>const)
        gate=dict(u=u,M=M,coeff=coeff,const=const,power=power,sign=(z>n)-(z<n),reciprocity=[GA.jacobi(M,v),GA.jacobi(v,M)])
    if m["mode"]=="return":
        new=z+1;new//=2**vp(new,2)
        assert gcd(3**h*v,new)==1
    actual=n;word=[]
    for _ in range(m["count"]):
        actual,a=T(actual);word.append(a)
    assert actual==m["actual"] and word==[1]*r+[2]*h+([m["deep"]] if m["deep"] else [])
    assert invert(m)==n
    return dict(m=m,S1=S1,S2=S2,gate=gate,before=center(n),target=target,word=word)

def height_counts(hmax):
    counts=[0]*(hmax+1)
    for n in range(1,3**hmax+1):
        h=addr(n)[0]
        if h<=hmax:counts[h]+=1
    euler=[1]+[0]*hmax
    for p in range(2,3**hmax+1):
        if factor(p)!={p:1}:continue
        h=addr(p)[0]
        if h<=hmax:
            for j in range(h,hmax+1):euler[j]+=euler[j-h]
    assert counts==euler
    return counts

def raw_gamma():
    rows=[]
    # Actual BBP rational prefix C_J; prime factorization of its reduced odd
    # denominator from the known lane factor support, never synthetic primes.
    for J in (0,1,6,10,25,63):
        C=GA.direct_C(J);den=C.denominator
        support={p for i in range(J+1) for l,_ in GA.LANES for p in factor(8*i+l)}
        support.add(2)
        exps={p:vp(den,p) for p in support if den%p==0}
        assert prod(p**e for p,e in exps.items())==den
        A=address_factors(exps)
        # Inverse valuation map without factoring the huge reconstructed integer.
        residual=Counter(dict(A[1]));residual[2]=A[0]
        for p,e in A[1]:
            for q,k in factor(p-1).items():residual[q]-=e*k
        assert {p:e for p,e in residual.items() if e}==exps and all(e>=0 for e in residual.values())
        odd=den//2**exps.get(2,0)
        assert chi4(odd)==prod(chi4(p)**e for p,e in exps.items() if p!=2)
        rows.append(dict(J=J,C=str(C),den=str(den),source_factors=sorted(exps.items()),address=A,odd_sign=chi4(odd)))
    return rows

def run():
    addresses=[];macros=[];steps=[];switches=[]
    for n in range(1,1501):
        A=addr(n);h,f=A
        assert decode(A)==n and A==firing(n)==firing(n,True)
        assert 2**h<=n<=3**h
        assert phi_steps(n)==h+int(n>1 and n%2==1)
        b=factor(n);remove={p:-1 for p in b if p!=2}
        assert addr(phi(n))==add(A,pack(int(n%2==0),{p:1 for p in remove}),-1)
        lo,hi=euler_bounds(A,8);l,u=log_bounds(n);l2,u2=log_bounds(2)
        assert lo<=u-h*l2 and hi>=l-h*u2
        for p in b:
            if p!=2:assert untree(tree(p))==p
        addresses.append([n,A,sorted(b.items()),str(lo),str(hi)])
    for n in range(3,8000,2):
        macros.append(audit_macro(n))
        steps.append(step(n))
    for t in range(1,5):
        r=2**t;n=2**(r+1)-1;y=2*3**r-1
        s=sub(center(y),addr(y+1));b=vp(3**r-1,2)
        assert b==t+2 and 3*s[0]>b-3
        switches.append(dict(t=t,r=r,n=n,y=y,S=s,b=b))
    large=[macro(2**(r+1)-1) for r in (50,100,256)]
    assert all(invert(m)==m["n"] for m in large)
    data=dict(addresses=addresses,macros=macros,steps=steps,switches=switches,large=large,height_counts=height_counts(6),raw_gamma=raw_gamma())
    summary=dict(addresses=len(addresses),macros=len(macros),steps=len(steps),returns=sum(m["m"]["mode"]=="return" for m in macros),captures=sum(m["m"]["mode"]=="capture" for m in macros),strict_macro_descents=sum(m["m"]["endpoint"]<m["m"]["n"] for m in macros),equal_macros=sum(m["m"]["endpoint"]==m["m"]["n"] for m in macros),increasing_macros=sum(m["m"]["endpoint"]>m["m"]["n"] for m in macros),switch_heights=[x["S"][0] for x in switches],height_counts=data["height_counts"],gamma_rows=len(data["raw_gamma"]),large_blocks=len(large))
    raw=gzip.compress(json.dumps(data,sort_keys=True,separators=(",",":")).encode(),mtime=0)
    parts=[]
    for i in range(0,len(raw),480000):
        name=f"receipt.json.gz.part{i//480000:02d}";chunk=raw[i:i+480000];(ROOT/name).write_bytes(chunk)
        parts.append(dict(file=name,bytes=len(chunk),sha256=hashlib.sha256(chunk).hexdigest()))
    manifest=dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),parts=parts)
    for name,x in (("RESULTS.json",summary),("RECEIPT_MANIFEST.json",manifest)):
        (ROOT/name).write_text(json.dumps(x,sort_keys=True,indent=2)+"\n")
    print(json.dumps(summary,sort_keys=True))

if __name__=="__main__":run()
