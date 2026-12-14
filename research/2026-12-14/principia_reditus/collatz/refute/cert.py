# XC-04(iii) certificate P_{j,2}(y_j) < (y_j/(x e^{1/3}(2j-1)^{1/6}))^2, P_{j,2}(y)=3^j nu_j(y mod 3^j)
import numpy as np, math
B=40; p=np.array([3.0*4.0**(-b) for b in range(1,B+1)])
nu=np.array([1.0]); NU={}
for j in range(1,16):
    m=3**j; mp=3**(j-1); base=(1+3*np.arange(mp,dtype=np.int64))%m
    new=np.zeros(m); inv2=pow(2,-1,m)
    for b in range(1,B+1): new[(base*pow(inv2,b,m))%m]+=p[b-1]*nu
    nu=new; NU[j]=nu
def A(y): t=3*y+1; a=(t&-t).bit_length()-1; return t>>a
for x in (1,3,7,9,11,27,97,871):
    y=x; hold=[]; ys=[x]
    for j in range(1,16):
        y=A(y); ys.append(y)
        P=3**j*NU[j][y%3**j]
        th=(y/(x*math.exp(1/3)*(2*j-1)**(1/6)))**2
        if P<th:
            rep=len(set(ys[:j]))<j
            hold.append((j,rep))
    print(x,"certificate holds at j:",[h[0] for h in hold],"all with repetition:",all(h[1] for h in hold))
print("P_{4,2}(1)=",81*NU[4][1])
