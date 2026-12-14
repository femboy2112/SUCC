import numpy as np
exec(open('energy.py').read().split('def tent')[0])
from fractions import Fraction
rs=[]
for B in [1024,4096,16384]:
    xs=np.array([z(n) for n in range(B,2*B)])
    Jl=J(xs)
    for q in [3,5,15,17,51,85,255,7,13,9,257,65537]:
        s=np.array([ (pow(16,n,q))/q for n in range(B,2*B)])
        xm=(xs+s)%1.0
        r=J(xm)/Jl; rs.append(r)
        # E_P check for P = ord
        P=1
        while pow(16,P,q)!=1: P+=1
        Elit=np.mean([J(xs[j::P]) for j in range(P)]); Emut=np.mean([J(xm[j::P]) for j in range(P)])
        print(B,q,P,"ratio %.4f"%r, "E_P lit %.6e mut %.6e"%(Elit,Emut), "J<=E", J(xm)<=Emut*(1+1e-9))
print("range",min(rs),max(rs))
