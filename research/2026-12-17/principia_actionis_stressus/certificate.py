"""Exact finite receipts for AS. No digits, float proof inputs or zeta zeros."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt, prod
import json

b=16

def g(n): return lcm(3,2*n-1)
def phase(x): return x%1
def centered(x): return phase(x+F(1,2))-F(1,2)
def rp(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def rq(n): return F(2,4*n-3)+F(2,8*n-5)+F(1,2*(2*n-1))-F(1,2*(8*n-1))
def isprime(p): return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def births(B): return [(p+1)//2 for p in range(2*B-1,4*B-2,2) if isprime(p)]
def sqsum(xs): return sum((x*x for x in xs),F(0))
def action(e,a,c): return sqsum(g(t)*e.get(t,F(0)) for t in range(a+1,c+1))

def trajectory(N,e):
    d=[F(0)]
    for t in range(1,N+1): d.append(b*d[-1]+e.get(t,F(0)))
    return d

def raw(N,edits=None):
    edits=edits or {}; P=Q=F(0); H=1; rows=[(P,Q,H,F(0),F(0))]
    for n in range(1,N+1):
        e=edits.get(n,F(0)); assert (g(n)*e).denominator==1
        P=b*P+rp(n)+e; Q=b*Q+rq(n)+e; H=lcm(H,g(n))
        vp=F((H*phase(P))//1,H); vq=F((H*phase(Q))//1,H)
        rows.append((P,Q,H,vp,vq))
    return rows

def green(x):
    y=phase(x); return y*y-y+F(1,6)

def E(x,B): return sum((green(y-z) for y in x for z in x),F(0))/B**2

def inner(x,y,B): return sum((green(z-w) for z in x for w in y),F(0))/B**2

def gram(a,c): return sum((F(b**(2*(c-t)),g(t)**2) for t in range(a+1,c+1)),F(0))

def endpoint_residual(e,d,a,c):
    G=gram(a,c); D=d[c]-b**(c-a)*d[a]
    lifted=[g(t)*e.get(t,F(0))-D/G*F(b**(c-t),g(t)) for t in range(a+1,c+1)]
    R=sqsum(lifted); A=action(e,a,c)
    assert A==D*D/G+R
    return D,G,R

def sewn(e,d,a,k,c):
    D,G,R=endpoint_residual(e,d,a,c)
    D1,G1,R1=endpoint_residual(e,d,a,k); D2,G2,R2=endpoint_residual(e,d,k,c)
    kap=b**(c-k)
    sewing=G/(G1*G2)*(D1-kap*G1*D/G)**2
    assert G==kap*kap*G1+G2 and D==kap*D1+D2
    assert R==sewing+R1+R2
    return sewing

def backward(N,n,e):
    return -sum((F(1,b**(t-n))*e.get(t,F(0)) for t in range(n+1,N+1)),F(0))

def K(N,n,m):
    return sum((F(1,b**(2*t-n-m)*g(t)**2) for t in range(max(n,m)+1,N+1)),F(0))

def root_triangle(A,D,C):
    # Exact predicate sqrt(A)<=sqrt(D)+sqrt(C).
    assert min(A,D,C)>=0
    return A<=D+C or (A-D-C)**2<=4*D*C

def mean(xs): return sum(xs,F(0))/len(xs)
def var(xs):
    u=mean(xs); return mean([(x-u)**2 for x in xs])
def cov(x,y):
    a=mean(x); d=mean(y); return mean([(u-a)*(v-d) for u,v in zip(x,y)])

def ranks(x):
    M=mean(x); L=len(x)
    return [v-M+F(1,2)-F(sum(w<v for w in x),L)-F(x.count(v),2*L) for v in x]

def seam(u,d):
    assert -1<d<1
    return abs(d) if u==0 else 2*max(F(0),-u-d,u+d-1)

def work(w,f,B):
    L=len(w); assert L==len(f) and L>0
    x=[phase(wi+fi) for wi,fi in zip(w,f)]; rho=ranks(w); rhox=ranks(x)
    om=[[F(0) for _ in w] for _ in w]; sm=F(0)
    for i in range(L):
        for j in range(i+1,L):
            u=phase(w[j]-w[i]); d=f[j]-f[i]
            sm+=seam(u,d)
            omega=(u+d)//1-F(int(phase(u+d)==0)-int(u==0),2)
            om[i][j]=omega; om[j][i]=-omega
    for j in range(L):
        assert rhox[j]-rho[j]==f[j]-mean(f)-sum(om[i][j] for i in range(L))/L
    loss=2*sm/B**2
    D=E(w,B)-F(1,6*B**2); A=E(x,B)-F(1,6*B**2)
    C=2*F(L,B)**2*var(f)
    assert A-D==F(L,B)**2*(4*cov(f,rho)+2*var(f))-loss
    assert root_triangle(A+loss,D,C)
    assert root_triangle(D,A,C)
    return A,D,loss,C

def shell(B,e):
    N=2*B; base=raw(N); alt=raw(N,e); delta=trajectory(N,e)
    f=[]; ref=[[],[]]; y=[[],[]]
    for n in range(B,N):
        assert alt[n][0]-base[n][0]==alt[n][1]-base[n][1]==delta[n]
        assert alt[n][0]-alt[n][1]==base[n][0]-base[n][1]
        assert phase(base[n][2]*base[n][0])==phase(alt[n][2]*alt[n][0])
        z=backward(N,n,e); assert delta[n]==F(delta[N],b**(N-n))+z
        f.append(centered(z))
        for l,W in enumerate((3,4)):
            ref[l].append(phase(base[n][W]+F(delta[N],b**(N-n))))
            y[l].append(alt[n][W]); assert y[l][-1]==phase(ref[l][-1]+f[-1])
    A=action(e,B,N); tail=sqsum(backward(N,n,e) for n in range(B,N))
    assert tail<=A/((b-1)**2*(2*B+1)**2)
    terms=[]; sew=[]
    for t in births(B):
        j=t-B
        for W in (0,1): terms.append(work(ref[W][j:],f[j:],B))
        for cloud in (ref,y):
            p,q=cloud[0][j:],cloud[1][j:]
            D=E(p,B)+E(q,B)-2*inner(p,q,B)
            assert D>=0
            mismatch=[]
            for a,c in zip(p,q):
                d=min(phase(a-c),phase(c-a)); mismatch.append(2*d*(1-d))
            assert D<=F(N-t,B**2)*sum(mismatch)
            sew.append(D)
    a,d,loss,_=map(mean,zip(*terms)); C=F(2)*A/((b-1)**2*(2*B+1)**2*B)
    assert root_triangle(a+loss,d,C) and root_triangle(d,a,C)
    return {"B":B,"cuts":len(births(B)),"action":str(A),"compensated_stress_bound":True,"seam_work_positive":bool(loss),"mixed_sewing_checks":len(sew)}

def lock_stage(B,prior,changes):
    N=2*B; base=raw(N,changes)
    primes=[p for p in range(max(5,2*prior+1),2*B,2) if isprime(p)]
    M=prod(primes)
    # Independent CRT: use centered representative of target and modular inverse.
    target=(-M*base[N][0]/b**B+F(1,2))//1
    new={}
    for p in primes:
        t=(p+1)//2; j=(target*pow((M//p)*pow(b,B-t,p),-1,p))%p
        if j>p//2: j-=p
        new[t]=F(j,p)
    edited={**changes,**new}; alt=raw(N,edited)
    delta=trajectory(N,edited); L=0
    while b**(L+1)*B<=M: L+=1
    assert action(edited,B,N)==0
    for n in range(1,N+1):
        assert alt[n][0]-alt[n][1]==base[n][0]-base[n][1]
        if n<=prior: assert alt[n]==base[n]
    for n in range(B,N):
        assert delta[n]==F(delta[N],b**(N-n))  # all bias is terminal winding, no local work
        original=alt[n][3]-delta[n]
        assert phase(original+F(delta[N],b**(N-n)))==alt[n][3]
    for n in range(B,B+L):
        x=alt[n][3]; assert min(x,1-x)<=F(1,B)+F(1,(8*n+1)**2)+F(1,alt[n][2])
    # Rigorous lower bound for Re first harmonic: cos x >=1-x²/2, pi<22/7.
    d=F(1,B)+F(1,(8*B+1)**2)+F(1,alt[B][2]); bias=F(L,B)*(1-2*F(22,7)**2*d*d)-F(B-L,B)
    assert bias>0
    A=action(edited,0,N)
    upper=F(9,4)*sum(p*p for p in range(5,2*N,2) if isprime(p))
    assert A<=upper
    return edited,{"B":B,"locked":L,"prior":prior,"cumulative_action":str(A),"shell_local_action":0,"normalized_cumulative_action_display":float(A/N**3),"raw_energy_per_clock_display":float(sqsum(edited.values())/N),"harmonic_lower_bound_display":float(bias),"same_null":True,"winding_only_on_shell":True}

def coset_action(B,ps):
    M=prod(ps); costs=[]; lift_checks=0
    for j in range(M):
        coeff=[]
        for p in ps:
            t=(p+1)//2; a=j*pow((M//p)*pow(b,B-t,p),-1,p)%p
            if a>p//2: a-=p
            coeff.append(a)
            for h in (-2,-1,1,2):
                assert 9*((a+p*h)**2-a*a)>=9*p*abs(h);lift_checks+=1
        assert phase(sum(F(b**(B-(p+1)//2)*a,p) for p,a in zip(ps,coeff)))==F(j,M)
        costs.append(9*sum(a*a for a in coeff))
    assert mean(list(map(F,costs)))==F(3,4)*sum(p*p-1 for p in ps)
    return {"endpoint_cosets":M,"lift_checks":lift_checks,"mean_action":str(mean(list(map(F,costs))))}

def literal_word(B):
    N=2*B; rows=raw(N)
    C=[row[0]-phase(row[2]*row[0])/row[2] for row in rows]
    # The original U differs from LC's V by a homogeneous integer for n>=1.
    # This does not affect the boundary-word phases on the shell.
    e={n:C[n]-b*C[n-1] for n in range(B+1,N+1)}
    A=action(e,B,N); f=[centered(backward(N,n,e)) for n in range(B,N)]
    w=[phase(F(C[N],b**(N-n))) for n in range(B,N)]
    H=rows[N][2]; A_N=int(H*C[N]); k=A_N%H; m=(A_N-k)//H
    assert ((A_N % b**B-k)*pow(H,-1,b**B))%b**B==m%b**B
    for n in range(B,N):
        r=N-n
        assert w[n-B]==(F(m%b**r)+F(k,H))/b**r
    x=[r[3] for r in rows[B:N]]
    assert x==[phase(u+v) for u,v in zip(w,f)]
    vals=[work(w[t-B:],f[t-B:],B) for t in births(B)]
    aa,dd,ll,_=map(mean,zip(*vals)); c=F(2)*A/((b-1)**2*(2*B+1)**2*B)
    assert root_triangle(aa+ll,dd,c) and root_triangle(dd,aa,c)
    return {"B":B,"source_tail_action_display":float(A),"amplitude_error_bound_squared_display":float(c),"literal_word_recovered":True}

def run():
    e={2:F(1,3),4:F(1,7),6:F(-2,11),8:F(1,15),11:F(-3,21),15:F(1,29)}; N=18
    d=trajectory(N,e)
    for n in range(1,N+1):
        f=centered(d[n]); w=d[n]-f; p=centered(d[n-1]); v=d[n-1]-p
        assert (w-b*v).denominator==1
        assert f-b*p+w-b*v==e.get(n,0)
    for a,k,c in ((0,4,18),(2,5,13),(7,11,18),(0,1,4)):
        sewn(e,d,a,k,c)
    for n in range(0,N):
        for m in range(0,N):
            assert 0<=K(N,n,m)<=F(1,b**abs(n-m)*(b*b-1)*(2*max(n,m)+1)**2)
    # Reverse convolution in exact terminal-zero and winding-only controls.
    zero={5:F(1,3),6:F(-16,3)}; dz=trajectory(12,zero); assert dz[-1]==0
    wind={4:F(1,7)}; dw=trajectory(12,wind); assert action(wind,4,12)==0
    assert centered(dw[5])-b*centered(dw[4])!=0
    assert backward(12,4,wind)==0
    # Full 16^3 endpoint word capacity on fixed fractional phase.
    assert len({phase(F(M,16**3)+F(1,7*16**3)) for M in range(16**3)})==16**3
    out={"scope":"finite exact checks; asymptotic theorems proved in manuscript","sewing_checks":4,"kernel_entries":N*N,"word_capacity":16**3,"mixed_shells":[],"literal_words":[],"hostile":[],"coset_action":coset_action(8,(5,7,11))}
    for B in (5,11,19,37):
        e={t:F((-1)**t*(1+t%3),g(t)) for t in range(B-1,2*B+1) if t%3!=1}
        out["mixed_shells"].append(shell(B,e));out["literal_words"].append(literal_word(B))
    # Seam collision/tie control independent of prime chronology.
    work([F(0),F(0),F(1,5),F(9,10)],[F(2,5),F(-2,5),F(1,4),F(-1,3)],4)
    changes={}
    for B,prior in ((97,5),(1501,194)):
        changes,receipt=lock_stage(B,prior,changes);out["hostile"].append(receipt)
    return out

if __name__=='__main__': print(json.dumps(run(),indent=2,sort_keys=True))
