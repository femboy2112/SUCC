import math
rows=[l.split() for l in open('research/2026-12-14/principia_reditus/pontis/refute/hf_out.txt')]
for i in range(0,len(rows)-1,2):
    a,b=rows[i],rows[i+1]
    if a[:4]!=b[:4]: continue
    d,mu,l,k=int(a[0]),float(a[1]),int(a[2]),float(a[3])
    t1=float(a[5][4:]);t2=float(b[5][4:]);lam=float(a[6][4:])
    h=d-.5;C=h*h-.25;beta=1/(16*C*h*h+3);cinf=1+2*l*(l+1)/beta
    res=t2-2*math.log(2*k/lam)
    print(f"d={d} mu={mu} l={l} k={k:7.0f} tau={t2:.10f} |np-diff|={abs(t2-t1):.1e} resid={res:+.4e} shelf_ratio={res*k*k/(cinf*math.log(k/lam)):.4f}")
