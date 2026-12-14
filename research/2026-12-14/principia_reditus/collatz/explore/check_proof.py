import numpy as np, itertools, math, random
from fractions import Fraction as Fr
# ---- nu_{j,2} float via convolution
def nu_list(J,A=45):
    out=[np.ones(1)]
    nu=np.ones(1)
    for j in range(J):
        N1=3**(j+1); base=3*np.arange(3**j,dtype=np.int64)+1; new=np.zeros(N1)
        inv2=pow(2,-1,N1); m=1; P=2*3**j
        for a in range(1,min(A,P)+1):
            m=(m*inv2)%N1; w=3.0*4.0**(-a)/(1-4.0**(-P))
            new+=np.bincount((base*m)%N1,weights=w*nu,minlength=N1)
        nu=new; out.append(nu)
    return out
NU=nu_list(12)
print("L coll  (17/25)^L  (3/5)^L  maxatom (4/5)^L")
for L in range(1,13):
    c=float((NU[L]**2).sum()); print(L, f"{c:.3e} {(17/25)**L:.3e} {(3/5)**L:.3e} {NU[L].max():.3e} {(4/5)**L:.3e}")
# ---- Fourier max over units vs bound
def law_S_mod(n,P,A=60):
    # law of sum of n iid q2 gaps mod P
    p=np.zeros(P); 
    for a in range(1,A+1): p[a%P]+=3*4.0**(-a)
    f=np.fft.fft(p); return np.real(np.fft.ifft(f**n))
for j in [6,8,10,12]:
    F=np.fft.fft(NU[j]) # F[k]=sum nu(z) e(-kz/N); |.| same as e(+)
    N=3**j; k=np.arange(N); units=(k%3!=0)
    mx=np.abs(F[units]).max()
    best=9
    for L in range(1,j):
        PL=2*3**(L-1); q=law_S_mod(j-L,PL)
        b=math.sqrt(3**L*q.max()*float((NU[L]**2).sum()))
        best=min(best,b)
    print("j",j,"max|nuhat| units",f"{mx:.4f}","best bound",f"{best:.4f}")
# ---- no-wrap & decomposition check by word enumeration
def word_data(w):
    j=len(w); K=0; C=0
    for a in w: C=3*C+(1<<K); K+=a
    M=1<<(K+1); r=(((1<<K)-C)*pow(3,-j,M))%M; y=(3**j*r+C)>>K
    assert (3**j*r+C)==y<<K
    z=(C*pow(2,-K,3**j))%(3**j)
    return K,C,r,y,z
bad=0;cnt=0
for j in range(1,7):
    for K in range(j,j+12):
        for comp in itertools.combinations(range(1,K),j-1):
            parts=[b-a for a,b in zip((0,)+comp,comp+(K,))]
            Kk,C,r,y,z=word_data(parts); cnt+=1
            if not (0<y<2*3**j and y%2==1 and y%(3**j)==z): bad+=1
            xi=Fr(C,1<<Kk); u=Fr(r,1<<(Kk+1))
            assert u==Fr(y,2*3**j)-xi/(2*3**j) and 0<xi<=Fr(3,2)**j-1
print("no-wrap words checked",cnt,"violations",bad)
# decomposition z = Q + 3^{m-L} U zF with reversed gaps
rng=random.Random(1)
for trial in range(2000):
    m=rng.randint(2,14); L=rng.randint(1,m-1)
    b=[1+int(-math.log(1-rng.random())/math.log(4)) for _ in range(m)]
    S=list(itertools.accumulate(b)); N=3**m
    z=sum(pow(3,i,N)*pow(2,-S[i],N) for i in range(m))%N
    Q=sum(pow(3,i,N)*pow(2,-S[i],N) for i in range(m-L))%N
    U=pow(2,-S[m-L-1],N)
    zF=sum(3**i*pow(2,-(S[m-L+i]-S[m-L-1]),3**L) for i in range(L))%(3**L)
    assert (Q+3**(m-L)*U*zF-z)%N==0
print("decomposition ok")
