import mpmath as mp
mp.mp.dps=30
q=7
F=lambda s: mp.mpf(q)**(s-1)/(2**s-1)-1
print("q=7 root", mp.findroot(F,(0.2,0.6),solver='bisect'), "min", min(F(mp.mpf(k)/1000)+1 for k in range(200,1000)))
print("2/(3pi^2)=",mp.mpf(2)/(3*mp.pi**2))
def A(y,q=5):
    t=q*y+1; a=(t & -t).bit_length()-1; return t>>a, a
y=7;seen=set();S=0
for i in range(20000):
    if y in seen: print("REPEAT",i);break
    seen.add(y); y,a=A(y); S+=a
print("5x+1 orbit of 7 after 20000 odd steps: bits",y.bit_length(),"mean gap",S/20000)
for s in (2,1.438032659):
    print("XC-11 s",s,[(2**s/(2**s-1))**j for j in (20,60)])
