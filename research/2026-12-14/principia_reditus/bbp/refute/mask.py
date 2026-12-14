import numpy as np
def uhat(t):
    # (1/16) sum_{d=0}^{15} e(-d t)
    d=np.arange(16)
    return np.exp(-2j*np.pi*np.outer(t,d)).mean(axis=1)
def g(t): return 1-np.exp(-2j*np.pi*t)
def muhat(h, eps, first_sign, depth=40):
    # law of sum d_k 16^-k, d_1 ~ p_{first_sign}, alternating
    out=np.ones(len(h),dtype=complex); s=first_sign
    for k in range(1,depth+1):
        t=h/16.0**k
        out*= uhat(t)+ s*eps*g(t)
        s=-s
    return out
H=200000
h=np.arange(1,H+1,dtype=float)
w=1/(2*np.pi**2*h**2)
for eps in [1/16,1/32,1/64,1/256,1/1024]:
    mp=muhat(h,eps,+1); mm=muhat(h,eps,-1)
    Jp=2*np.sum(np.abs(mp)**2*w); Jm=2*np.sum(np.abs(mm)**2*w)
    nu=(mp+mm)/2
    Jnu=2*np.sum(np.abs(nu)**2*w)
    # mutation by 1/17: even times +1/17 on mu_+, odd times +16/17 on mu_-
    nup=(np.exp(-2j*np.pi*h/17)*mp+np.exp(-2j*np.pi*h*16/17)*mm)/2
    Jnup=2*np.sum(np.abs(nup)**2*w)
    print("eps=%g  J(nu)/eps^4=%.5f  E2/eps^2=%.5f  Jmut/eps^2=%.5f  ratio=%.3e"%(eps,Jnu/eps**4,(Jp+Jm)/2/eps**2,Jnup/eps**2,Jnup/Jnu))
