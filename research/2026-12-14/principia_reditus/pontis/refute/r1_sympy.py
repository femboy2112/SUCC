import sympy as sp
y,h,mu,L,beta,w=sp.symbols('y h mu L beta w',positive=True)
C=h**2-sp.Rational(1,4); D=y**2-C
F=2*(y-h); R=sp.sqrt(beta*y); dyds=2*y*(y-h)/sp.sqrt(D)
Rs=sp.diff(R,y)*dyds; Rss=sp.diff(Rs,y)*dyds
V=F*(mu**2+L/R**2)+Rss/R
Vclaim=2*(y-h)*(mu**2+L/(beta*y))+(y-h)**2/D+2*y*(y-h)*(h*y-C)/D**2
print("V identity:",sp.simplify(V-Vclaim))
# also check dx/dy=sqrt(D)/y and ds=dx/F => ds/dy = sqrt(D)/(2y(y-h))
Vb=(y-h)**2/D+2*y*(y-h)*(h*y-C)/D**2
dVb=sp.diff(Vb,y).subs(y,w+h)
claim=8*(32*h**2*w**3-4*w**3+12*h*w**2+3*w+h)/(4*w**2+8*h*w+1)**3
print("dVb identity:",sp.simplify(dVb-claim))
# horizon slope
Vw=Vclaim.subs(y,w+h)
print("c_- :",sp.simplify(sp.limit(Vw/w,w,0)))
# outer expansion of Vb
t=sp.symbols('t',positive=True)
print("Vb outer:",sp.series(Vb.subs(y,1/t),t,0,4))
# (vi) bound margin: (8h+1/(2h))w - Vb >= 0 ? numerator
m=sp.together(((8*h+1/(2*h))*w-Vb.subs(y,w+h)))
num=sp.expand(sp.numer(m)); print("vi numerator coeffs (in w):",sp.Poly(num,w).all_coeffs())
