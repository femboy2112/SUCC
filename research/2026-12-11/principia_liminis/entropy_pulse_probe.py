import sympy as s
from fractions import Fraction as F
from math import factorial
x=s.symbols('x',real=True); f=256*x**4*(1-x)**4
I=s.integrate(s.diff(f,x)**2,(x,0,1))
B=lambda a,b:F(factorial(a-1)*factorial(b-1),factorial(a+b-1))
J=1048576*(B(7,7)-4*B(8,7)+4*B(9,7))
assert I==s.Rational(J.numerator,J.denominator)==s.Rational(262144,45045)
print('Entropy-pulse energy, independent beta integral and polynomial integration agree:',I)
