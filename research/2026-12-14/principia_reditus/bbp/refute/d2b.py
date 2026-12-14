import numpy as np
H=2_000_000
h=np.arange(1,H+1,dtype=float); t=h/256
e=lambda x: np.exp(-2j*np.pi*x)
S=1-e(t)-e(16*t)+e(17*t)
sinc=np.where(np.abs(np.sin(np.pi*t))<1e-15,1.0,(1-e(t))/(2j*np.pi*t))
# at integer t, (1-e(t))=0 -> sinc 0 unless t=0
print("cell-smeared J(w) =", 2*np.sum(np.abs(S*sinc)**2/(2*np.pi**2*h**2)))
print("point-mass J(w)   =", 2*np.sum(np.abs(S)**2/(2*np.pi**2*h**2)))
print("1/96 =",1/96)
