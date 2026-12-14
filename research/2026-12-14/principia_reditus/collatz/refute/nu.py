# Independent float nu_j by the reverse recursion Z = 2^{-b}(1+3Z'), gaps b<=40 (no periodic-class weights).
import sys, numpy as np, math
from scipy.special import polygamma, zeta
J=int(sys.argv[1])
nu=np.array([1.0])  # j=0: Z mod 1
B=40
p=np.array([3.0*4.0**(-b) for b in range(1,B+1)])
for j in range(1,J+1):
    m=3**j; mp=3**(j-1)
    base=(1+3*np.arange(mp,dtype=np.int64))%m
    new=np.zeros(m)
    inv2=pow(2,-1,m)
    for b in range(1,B+1):
        t=(base*pow(inv2,b,m))%m
        new[t]+=p[b-1]*nu
    nu=new
    z=np.arange(m,dtype=np.int64)
    y=np.where(z%2==1,z,z+m)
    V=y/(2.0*m)
    G=polygamma(1,1+V)
    Eg=float(np.dot(nu,G))
    b2=(1-m)//2 % m
    ph=np.exp(2j*np.pi*((b2*z)%m)/m)
    nh=abs(np.dot(nu,ph))
    p3=float(nu[(y%4)==3].sum())
    if j>=8:
        print(f"j={j} mass={nu.sum():.15f} E_nu[g(V)]={Eg:.8f} encl=[{Eg:.8f},{Eg+zeta(3)*2.0**-j:.8f}] 3^jA_j~{Eg*2/(3*math.pi**2):.8f} |nuhat(1/2)|={nh:.4f} P(y=3mod4)={p3:.4f}",flush=True)
