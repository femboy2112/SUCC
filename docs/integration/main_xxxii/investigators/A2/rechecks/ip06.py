import math
def debruijn(k,n):
    a=[0]*k*n; seq=[]
    def db(t,p):
        if t>n:
            if n%p==0: seq.extend(a[1:p+1])
        else:
            a[t]=a[t-p]; db(t+1,p)
            for j in range(a[t-p]+1,k): a[t]=j; db(t+1,t)
    db(1,1); return seq
def B2(x): x-=math.floor(x); return x*x-x+1/6
for b,k in [(2,k) for k in range(2,11)]:
    d=debruijn(b,k); d=d+d[:k-1]; L=len(d)+k
    h=[0]*L+d; w=h+[b-1-x for x in h]; N=len(w)
    pts=[]
    for s in range(N):
        r=(w[s:]+w[:s])[:60]; pts.append(sum(x*b**-(i+1) for i,x in enumerate(r)))
    # J via Fourier truncated: J=sum_h |mu_hat|^2/(2pi^2h^2)
    J=sum(B2(x-y) for x in pts for y in pts)/N/N if N<3000 else None
    near0=sum(1 for x in pts if min(x,1-x)<1e-3)/N
    print(k,N,J,near0)
