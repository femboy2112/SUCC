from fractions import Fraction as F
import random, math
random.seed(7)
def fr(x): return x - math.floor(x)
def B2(x): x=fr(x); return x*x-x+F(1,6)
def J(mu): return sum(p*q*B2(x-y) for x,p in mu.items() for y,q in mu.items())
def push(mu,b):
    out={}
    for x,p in mu.items(): y=fr(b*x); out[y]=out.get(y,0)+p
    return out
def randmu(n,den=97):
    xs=random.sample(range(den),n); w=[random.randint(1,9) for _ in xs]; s=sum(w)
    return {F(x,den):F(wi,s) for x,wi in zip(xs,w)}
bad=0
for trial in range(300):
    n=random.randint(1,7); mu=randmu(n)
    xs=sorted(mu); n=len(xs)
    ell=[fr(xs[(i+1)%n]-xs[i]) if n>1 else F(1) for i in range(n)]
    m=F(1,2)-sum(x*p for x,p in mu.items())
    # D at right of x_i: cdf through i minus x_i minus m
    cdf=0; a=[]
    for i,x in enumerate(xs):
        cdf+=mu[x]; a.append(cdf-x-m-ell[i]/2)
    gapform=sum(l**3 for l in ell)/6+2*sum(l*t*t for l,t in zip(ell,a))
    if gapform!=J(mu): bad+=1
    # Pseudo-inverse form: solve L u = dp, compare u.dp
    pst=[(ell[i-1]+ell[i])/2 for i in range(n)]
    dp=[mu[xs[i]]-pst[i] for i in range(n)]
    u=[F(0)]
    for l,t in zip(ell,a): u.append(u[-1]-2*l*t)
    assert u[-1]==0
    if n>1 and sum(ui*d for ui,d in zip(u,dp))!=2*sum(l*t*t for l,t in zip(ell,a)): bad+=1
    for b in (2,3,16):
        # chart identity via Fourier? use direct: beta = J - b^-2 J(T mu); check beta = pair energy with G_pr
        Gpr=lambda x: B2(x)-F(1,b*b)*B2(b*x)
        beta=sum(p*q*Gpr(x-y) for x,p in mu.items() for y,q in mu.items())
        if beta != J(mu)-F(1,b*b)*J(push(mu,b)): bad+=1
        Kb=lambda x: b*max(F(0),1-b*min(fr(x),1-fr(x)))-1
        K=sum(p*q*Kb(x-y) for x,p in mu.items() for y,q in mu.items())
        if not (8*beta<=K<=2*b*b*beta): bad+=1
        # central difference identity at random points
        a_=F(1,b)
        for _ in range(5):
            x=F(random.randint(0,999),1000); d=min(fr(x),1-fr(x))
            if B2(x)-(B2(x+a_)+B2(x-a_))/2 != max(F(0),a_-d)-a_*a_: bad+=1
print("IP identity mismatches:",bad)
# IP-CURRENT: r_j(y)=alpha_j+F_j(y)-F(y)/b vs D((j+y)/b)-mean
def Dfun(mu):
    xs=sorted(mu); m=F(1,2)-sum(x*p for x,p in mu.items())
    def D(x):
        x=fr(x); return sum(p for z,p in mu.items() if z<=x)-x-m
    return D
bad=0
for trial in range(200):
    mu=randmu(random.randint(1,6)); b=random.choice([2,3,4,16]); D=Dfun(mu)
    mj=[F(0)+sum(p for x,p in mu.items() if math.floor(b*x)==j) for j in range(b)]
    Mlt=[F(sum(mj[:j])) for j in range(b)]
    for _ in range(6):
        y=F(random.randint(0,1000),1001)
        Fj=[sum(p for x,p in mu.items() if math.floor(b*x)==j and fr(b*x)<=y) for j in range(b)]
        Ft=F(sum(Fj))
        mean=sum(D((k+y)/b) for k in range(b))/b
        for j in range(b):
            alpha=Mlt[j]-sum(Mlt)/b-(j-F(b-1,2))/b
            if D((j+y)/b)-mean != alpha+Fj[j]-Ft/b:
                bad+=1
                if bad<3: print(mu,b,y,j,D((j+y)/b)-mean, alpha+Fj[j]-Ft/b)
print("IP-CURRENT mismatches:",bad)
# IP-06 binary hostile cycle, b=2 k=2..4
def debruijn(k,n):
    a=[0]*k*n; seq=[]
    def db(t,p):
        if t>n:
            if n%p==0: seq.extend(a[1:p+1])
        else:
            a[t]=a[t-p]; db(t+1,p)
            for j in range(a[t-p]+1,k): a[t]=j; db(t+1,t)
    db(1,1); return seq
for b,k in [(2,2),(2,3),(2,4),(2,5),(3,2)]:
    d=debruijn(b,k); d=d+d[:k-1]; L=len(d)+k
    h=[0]*L+d; w=h+[b-1-x for x in h]; N=len(w); den=b**N-1
    pts=[]
    for s in range(N):
        r=w[s:]+w[:s]; num=0
        for x in r: num=num*b+x
        pts.append(F(num,den))
    assert len(set(pts))==N
    mu={x:F(1,N) for x in pts}
    assert push(mu,b)==mu and {fr(1-x):p for x,p in mu.items()}==mu
    j=J(mu); beta=j-F(1,b*b)*J(push(mu,b))
    print(b,k,N,float(j),"beta=(1-b^-2)J:",beta==(1-F(1,b*b))*j, "limit 1/24=",1/24)
