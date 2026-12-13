"""Independent exact graph matrix and symbolic stress controls; requires SymPy."""
import sympy as s

T=lambda n: n//2 if n%2==0 else (3*n+1)//2
expected={
 (8,3):s.Rational(183709,7763220),
 (16,3):s.Rational(1731865,142784964),
 (16,7):s.Rational(3619601,401361156),
 (24,7):s.Rational(5359122407,1285064894428),
 (32,27):s.Rational(5,2916),
}
for (R,x),target in expected.items():
    dim=R-2
    Q=s.zeros(dim)
    for n in range(1,2*R+1):
        y=T(n)
        v=s.zeros(dim,1)
        if 3<=n<=R:v[n-3]+=1
        if 3<=y<=R:v[y-3]-=1
        Q+=s.Rational(1,n*n)*(v*v.T)
    a=1/Q.inv()[x-3,x-3]
    r=0;y=x;steps=0
    while y>2 and steps<10000:
        r+=y*y;y=T(y);steps+=1
    assert y<=2
    assert a==target
    assert 0<=a-s.Rational(1,r)<=s.Rational(1,R//2)
    print(R,x,'capD',a,'true',s.Rational(1,r))
t,x=s.symbols('t x')
f=s.Matrix([s.Function('f')(t,x),s.Function('g')(t,x)])
M=s.Matrix([[2,1],[1,4]])
coords=[t,x];metric=s.diag(-1,1);df=[f.diff(q) for q in coords]
V=(f.T*M*f)[0]/2
K=sum(metric[i,j]*(df[i].dot(df[j])) for i in range(2) for j in range(2))
Tens=s.Matrix(2,2,lambda i,j:df[i].dot(df[j])-metric[i,j]*(K/2+V))
box=-f.diff(t,2)+f.diff(x,2)
for j in range(2):
    div=sum(metric[i,i]*s.diff(Tens[i,j],coords[i]) for i in range(2))
    assert s.simplify(div-(box-M*f).dot(df[j]))==0
print('symbolic stress divergence identity: 2 components passed')
