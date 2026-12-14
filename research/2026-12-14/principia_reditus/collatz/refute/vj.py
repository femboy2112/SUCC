import numpy as np, math
N=1<<23
x=np.arange(1,N,2,dtype=np.int64)
om=np.zeros(x.shape)
for l in range(0,60): om+=8/(math.pi**2*(2.0**(l+1)*x-1)**2)
y=x.copy(); K=np.zeros_like(x); alive=x>=3
lx=np.log2(x.astype(float)); L3=math.log2(3); L10=math.log2(10)
border=0
out={}
for j in range(1,41):
    t=3*y+1
    a=np.zeros_like(t)
    tt=t.copy()
    while True:
        ev=(tt&1)==0
        if not ev.any(): break
        tt[ev]>>=1; a[ev]+=1
    y=tt; K+=a
    d=(j+1)*L3+K-(j*L10+lx)
    border+=int((np.abs(d)<1e-9).sum())
    alive&= d<=1e-12
    if j in (10,20,30,40):
        minimal = y < 2*3**j
        out[j]=float(om[alive&minimal].sum())
        print(f"V_{j}(3) over odd x<2^23 = {out[j]:.4e}   (claim: 10:2.5323e-3 20:2.0017e-3 30:1.9147e-3 40:1.8427e-3)",flush=True)
print("borderline gate comparisons:",border, "max state", int(y.max()))
