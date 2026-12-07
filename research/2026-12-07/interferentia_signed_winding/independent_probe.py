from fractions import Fraction as F
import json

P = (4,0,0,-2,-1,-1,0)
Z = (8,-8,-4,-8,-2,-2,1)
b = 16
d = 16

def r(w,n):
    return sum((F(a,8*(n-1)+i+1) for i,a in enumerate(w)),F(0))

def states(w,N):
    u=[F(0)]
    for n in range(1,N+1):u.append(b*u[-1]+r(w,n))
    return u

U=states(P,90);V=states(Z,90)
count=0;wrong=0;scaled=0
for mu in (F(1,3),F(-7,5),F(19,2)):
    W=tuple(F(p)+mu*z for p,z in zip(P,Z)); S=states(W,90)
    for n in range(1,65):
        for ell in (0,1,4,5):
            def D(u,n):return u[n+d]-u[n]
            K=sum((b**(ell-j)*(r(W,n+d+j)-r(W,n+j)) for j in range(1,ell+1)),F(0))
            H=b**ell*D(S,n)
            assert H+K==D(S,n+ell)
            assert H==b**ell*(D(U,n)+mu*D(V,n))
            count+=2
            if ell and (H-K-D(S,n+ell))%1:wrong+=1
        assert S[n]==U[n]+mu*V[n];scaled+=1
# Independent symbolic source checks, not a transcendence or distribution test.
import sympy as s
t,u=s.symbols('t u'); I=s.I
p=sum(a*t**i for i,a in enumerate(P));z=sum(a*t**i for i,a in enumerate(Z));den=16-t**8
C=(1+I*(t-1))/(1-I*(t-1));L=(2-t**2)/(t*t-2*t+2)
assert s.cancel(p/den-s.diff(C,t)/(8*I*C)-s.diff(L,t)/(8*L))==0
assert s.cancel(z/den-s.diff(L,t)/(2*L))==0
assert s.cancel((z/den).subs(t,1)+1)==0
assert s.cancel((p/den)/(1-t)).subs(t,1)==1
print(json.dumps(dict(replay_comparisons=count,wrong_sign_witnesses=wrong,weighted_states=scaled,symbolic_identities=4)))
