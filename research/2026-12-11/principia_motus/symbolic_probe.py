import sympy as s
u,T,a=s.symbols('u T a', positive=True)
K=a*u**2/(T+u)**3
f=s.factor(s.diff(K,u)+K**2/2)
assert s.simplify(f-a*u*(2*T**3+3*T**2*u+(a/2-1)*u**3)/(T+u)**6)==0
J=s.integrate(K**2,(u,0,s.oo)); assert s.simplify(J-a*a/(5*T))==0
I=a*(s.log(1+u/T)+2*T/(T+u)-T**2/(2*(T+u)**2)-s.Rational(3,2)); assert s.simplify(s.diff(I,u)-K)==0
assert s.simplify(I.subs(u,0))==0
print(s.__version__, 'Kprime+K^2/2:',f,'; integrated K^2:',J,'; redshift integral:',I)
