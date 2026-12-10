import sympy as s
from fractions import Fraction as Q
from itertools import permutations
P,T,U=s.symbols('P T U', real=True)
S=s.factor
base=s.Matrix([[2,-1,1],[-1,P,-s.Rational(2,3)],[1,-s.Rational(2,3),s.Rational(4,9)]])
bi=base.inv().applyfunc(S)
assert base.det()==-P/9
C={}
for key,value in [((0,0,0),-4),((0,0,1),1),((1,1,1),T),((1,2,2),s.Rational(4,9)),((2,2,2),-s.Rational(16,27))]:
    for p in set(permutations(key)): C[p]=s.sympify(value)
D={}
for key,value in [((0,0,0,0),12),((0,0,0,1),-2),((1,1,1,1),U),((1,2,2,2),-s.Rational(16,27)),((2,2,2,2),s.Rational(32,27))]:
    for p in set(permutations(key)): D[p]=s.sympify(value)
# Hessian curvature independently of fourth derivatives.
Ric=s.Matrix(3,3,lambda j,l:S(sum(bi[i,k]*bi[a,b]*(C.get((i,l,a),0)*C.get((j,k,b),0)-C.get((i,k,a),0)*C.get((j,l,b),0))/4 for i in range(3) for k in range(3) for a in range(3) for b in range(3))))
R=S(s.trace(bi*Ric)); assert S(R-6*(16*P**2-23*P+T+8)/P**2)==0
H=s.diag(1,1,10); trH=S(s.trace(bi*H)); a_trace=S((trH-R)/2); A=(Ric+a_trace*base-H).applyfunc(S)
assert S(s.trace(bi*A)-a_trace)==0
V=-a_trace
# Direct four-dimensional Christoffels at the native Gamma point with the chosen radius jet.
g=s.diag(base,s.Integer(1)); gi=s.diag(bi,s.Integer(1)); n=4
first=[s.Matrix(n,n,lambda i,j:C.get((k,i,j),0)) for k in range(n)]
second=[[s.Matrix(n,n,lambda i,j:D.get((k,l,i,j),0) if i<3 and j<3 else (2*A[k,l] if i==j==3 and k<3 and l<3 else 0)) for l in range(n)] for k in range(n)]
dgi=[(-gi*first[k]*gi).applyfunc(S) for k in range(n)]
def low(e,b,d): return first[b][e,d]+first[d][e,b]-first[e][b,d]
def dlow(k,e,b,d): return second[k][b][e,d]+second[k][d][e,b]-second[k][e][b,d]
G=[[[S(sum(gi[a,e]*low(e,b,d) for e in range(n))/2) for d in range(n)] for b in range(n)] for a in range(n)]
dG=[[[[S(sum(dgi[k][a,e]*low(e,b,d)+gi[a,e]*dlow(k,e,b,d) for e in range(n))/2) for d in range(n)] for b in range(n)] for a in range(n)] for k in range(n)]
R4=s.Matrix(n,n,lambda b,d:S(sum(dG[a][a][d][b]-dG[d][a][a][b]+sum(G[a][a][e]*G[e][d][b]-G[a][d][e]*G[e][a][b] for e in range(n)) for a in range(n))))
assert all(S(z)==0 for z in R4-s.diag(H,s.Integer(0))-V*g)
Tmat=s.diag(H,s.Integer(0))-g*(trH/2+V)
assert all(S(z)==0 for z in R4-g*s.trace(gi*R4)/2-Tmat)
print('SymPy',s.__version__,'16 full ambient-circle Einstein components: PASS, symbolic P,T,U')
# Rational integral-tail bounds on actual P=psi_1(2), T=psi_2(2).
p0=sum((Q(1,k*k) for k in range(2,129)),Q(0)); pl=p0+Q(1,129); pu=p0+Q(1,128)
t0=sum((Q(1,k**3) for k in range(2,129)),Q(0)); tl=-2*(t0+Q(1,2*128**2)); tu=-2*(t0+Q(1,2*129**2))
lo=16*pl**2-23*pu+tl+8; hi=16*pu**2-23*pl+tu+8
assert lo<hi<0 and 6*lo/pl**2>-10
assert Q(95)/pl-184 < -35
print('Actual polygamma intervals certify -10<R3<0, trace_g(H)<-35, V>25/2: PASS')
