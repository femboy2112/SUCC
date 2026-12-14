# Tao's oscillation Osc_{m,n} (eq. 1.24) for the radix-four law (FSM_4's law) vs Geom(2) (Tao's law).
import numpy as np, math
def run(pfun,label,J=15,B=60):
    p=np.array([pfun(b) for b in range(1,B+1)])
    nu=np.array([1.0]); H=0.0
    for j in range(1,J+1):
        m=3**j; mp=3**(j-1); base=(1+3*np.arange(mp,dtype=np.int64))%m
        new=np.zeros(m); inv2=pow(2,-1,m)
        for b in range(1,B+1): new[(base*pow(inv2,b,m))%m]+=p[b-1]*nu
        nu=new
        if j in (6,9,12,15):
            row=[]
            for mm in (1,2,3,4):
                cls=nu.reshape(-1,3**mm).sum(axis=0)   # mass of each class Y mod 3^mm (index = z mod 3^mm)
                smooth=np.tile(cls*3.0**(mm-j),3**(j-mm))
                row.append(np.abs(nu-smooth).sum())
            nz=nu[nu>0]; Hn=-(nz*np.log(nz)).sum()
            print(f"{label} n={j}: Osc_(m,n) m=1..4 = {[round(r,4) for r in row]}   H(nu_n)/(n log3)={Hn/(j*math.log(3)):.3f}",flush=True)
pa=lambda b:3.0*4.0**(-b); pg=lambda b:2.0**(-b)
ent=lambda f:-sum(f(b)*math.log(f(b)) for b in range(1,200))
print("entropy per gap (nats): radix-four",round(ent(pa),4),"Geom(2)",round(ent(pg),4),"log 3",round(math.log(3),4))
run(pa,"radix-4"); run(pg,"Geom(2)")
