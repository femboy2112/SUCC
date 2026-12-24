import math
def Phi(x):
    x=abs(x); s=0.0
    for n in range(1,8):
        y=math.pi*n*n*math.exp(2*x)
        if y>800: break
        s+=(4*y*y-6*y)*math.exp(x/2-y)
    return s
# moments by Simpson on [0,3]
def mom(j,N=60000,X=3.0):
    h=X/N; s=0.0
    for i in range(N+1):
        x=i*h; w=1 if i in (0,N) else (4 if i%2 else 2)
        s+=w*x**j*Phi(x)
    return 2*s*h/3
M0,M2,M4=mom(0),mom(2),mom(4)
V=M2/M0; k4=M4/M0-3*V*V; K0=-2*k4/V**2
print('M0=xi(1/2)~',M0,' V(0)=',V,' kappa4=',k4,' K_Xi(0)=',K0)
# exterior b=14 via formula V_Xi=V_zeta+S2-(b-1)^-2 etc. using von Mangoldt sums
def vm(N):
    lam=[0.0]*(N+1)
    for p in range(2,N+1):
        if all(p%q for q in range(2,int(p**.5)+1)):
            pk=p
            while pk<=N: lam[pk]=math.log(p); pk*=p
    return lam
lam=vm(2000)
b=14.0
W=lambda j:sum(lam[n]*math.log(n)**(j-1)*n**(-b) for n in range(2,2001))
S=lambda j:sum((b+2*n)**(-j) for n in range(1,200000))+ (b+400000)**(1-j)/(2*(j-1))
V=W(2)+S(2)-1/(b-1)**2; V1=-W(3)-2*S(3)+2/(b-1)**3; V2=W(4)+6*S(4)-6/(b-1)**4
print('b=14: V',V,'VV\'\'-V\'^2',V*V2-V1*V1,' K=',-2*(V*V2-V1*V1)/V**3)
# TEX-03 single prime K=-4 check numerically
p=3;a=1.7
Vp=lambda a:math.log(p)**2*p**-a/(1-p**-a)**2
h=1e-4; lv=lambda a:math.log(Vp(a)); d2=(lv(a+h)-2*lv(a)+lv(a-h))/h/h
print('K_p',-2*d2/Vp(a))
