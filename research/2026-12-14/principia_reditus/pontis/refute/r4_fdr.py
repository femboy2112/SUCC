import mpmath as mp, numpy as np
mp.mp.dps=30
T=mp.mpf(3)/(2*mp.pi)  # T_H(d=2)=h/pi
print("T_H(d=2)=",T)
k=1;g=mp.mpf(1)/2
for M in (mp.mpf('0.01'),mp.mpf('0.1'),1,10,100,1000,mp.mpf(10)**5):
    chi2=lambda w: g*w/((k-M*w*w)**2+(g*w)**2)
    w0=mp.sqrt(k/M)
    var=mp.quad(lambda w: mp.coth(w/(2*T))*chi2(w),[0,w0/2,w0,2*w0,mp.inf])/mp.pi
    ub=T/k+1/(12*M*T)
    print(f"M={mp.nstr(M,6):>8} Var h={mp.nstr(var,6)} ratio={mp.nstr((var-T/k)/(1/(12*M*T)),5)} inside={T/k<=var<=ub}")
# XP-11(d) S_rel table
def g_(x): return (x+1)*np.log1p(x)-(x*np.log(x) if x>0 else 0.0)
def srel(Om,N,T=float(T),E=1.0):
    ws=np.linspace(Om,2*Om,N) if N>1 else np.array([Om])
    s=0.0; vh=0.0
    for w in ws:
        nb=1/np.expm1(w/T); c=E/(N*w)
        nu=np.sqrt((nb+.5+2*c)*(nb+.5))
        s+=w*c/T+g_(nb)-g_(nu-.5)
        vh+=w*(E/N)/np.tanh(w/(2*T))
    return s, vh+2*E*E/N
for Om in (1,10):
    print(Om,[round(srel(Om,N)[0],4) for N in (1,10,100,1000)], "VarH(N=1000)=",round(srel(Om,1000)[1],4))
