# Exploratory: inverse-square reference nu_{j,2} on Z/3^j via z'=2^{-a}(3z+1) mod 3^{j+1}, a~3*4^{-a}
import numpy as np, sys, time
from scipy.special import polygamma
def g(u):  # zeta(2,1+u)=psi_1(1+u)
    return polygamma(1,1.0+u)
J=int(sys.argv[1]) if len(sys.argv)>1 else 12
A=45
nu=np.ones(1)
for j in range(0,J):
    N=3**j; N1=3**(j+1)
    base=3*np.arange(N,dtype=np.int64)+1
    new=np.zeros(N1)
    inv2=pow(2,-1,N1); m=1
    P=2*3**j  # order of 2 mod 3^{j+1}
    for a in range(1,min(A,P)+1):
        m=(m*inv2)%N1
        w=3.0*4.0**(-a)/(1-4.0**(-P))
        idx=(base*m)%N1
        np.add.at(new,idx,w*nu) if False else None
        new+=np.bincount(idx,weights=w*nu,minlength=N1)
    nu=new
    jj=j+1; N=3**jj
    z=np.arange(N,dtype=np.int64)
    yt=np.where(z%2==1,z,z+N).astype(np.float64)
    V=yt/(2.0*N)
    Elo=float(np.dot(nu,g(V)))
    Ehi=float(np.dot(nu,g(np.maximum(V-2.0**(-jj-1),0))))
    odd=float(nu[z%2==1].sum())
    # Fourier low freq of V
    f1=complex(np.dot(nu,np.exp(2j*np.pi*V)))
    print(jj, f"mass={nu.sum():.15f} E_lo={Elo:.10f} E_hi={Ehi:.10f} Podd={odd:.6f} |F1(V)|={abs(f1):.6f} 3^jA_j~{(8/(3*np.pi**2))/4*Elo:.8f}",flush=True)
