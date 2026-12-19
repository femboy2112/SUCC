import mflux as mf, json, math
from fractions import Fraction as F
r=mf.run(92,365,(3,2),L=2,m=3); print({k:r[k] for k in ['E_B','telescoping_residual','isometry_failures','MR03_bound_ok']})
r=mf.run(547,821,(1,1),L=2,m=3); print({k:r[k] for k in ['E_B','telescoping_residual','isometry_failures','MR03_bound_ok']})
# RP-02 kernel check for L=2
for (lo,hi,w) in [(92,365,(3,2)),(547,821,(1,1))]:
    co=mf.cohort(lo,hi,w);B=len(co);N=[c[0] for c in co];M=[c[1] for c in co];A=N[1]-N[0];C=M[1]-M[0]
    x=[mf.frac(mf.U[n]) for n in N];y=[mf.frac(mf.U[m]) for m in M];v=1
    d=[mf.ee(v*y[i])-mf.ee(v*x[i]) for i in range(B)]
    RA=16**A;RC=16**C
    K=lambda dx,dy: 1+2*math.cos(2*math.pi*float(mf.frac(v*RA*dx)))+2*math.cos(2*math.pi*float(mf.frac(v*RC*dy)))
    E1=sum((d[i]*d[k].conjugate()).real*K(x[i]-x[k],y[i]-y[k]) for i in range(B) for k in range(B))/B**2
    def Phi(a,b): return sum(mf.ee(a*x[i]+b*y[i]) for i in range(B))/B
    Gam=[(0,0),(v*RA,0),(-v*RA,0),(0,v*RC),(0,-v*RC)]
    E2=sum(abs(Phi(g1,g2+v)-Phi(g1+v,g2))**2 for g1,g2 in Gam)
    print(w,'RP-02 kernel E',E1,'direct bank E',E2)
