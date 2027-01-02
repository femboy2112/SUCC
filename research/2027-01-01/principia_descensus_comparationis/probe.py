"""Exact finite reflection/shift/carry/norm/translation controls. Standard library."""
from fractions import Fraction as Q
from math import comb, factorial, prod
from itertools import product
import json

def vp_int(v,p):
    assert v
    v=abs(v); k=0
    while v%p==0: v//=p;k+=1
    return k

def vp(v,p):
    v=Q(v)
    return vp_int(v.numerator,p)-vp_int(v.denominator,p)

def carries(n,p):
    c=k=0; m=n
    while m or c:
        c=(2*(m%p)+c)//p; k+=c; m//=p
    return k

def token_mul(a,b):return (a[0]*b[0],a[1]+b[1])
def token_div(a,b):return (a[0]/b[0],a[1]-b[1])
def token_pow(a,k):return (a[0]**k,a[1]*k)
def actual_F(N,z,H):
    return (prod(1+z/n for n in range(1,N+1)), -z*H)
def shift(N,z,H):
    return ((N+1+z)/(z+1),-H)
def g(z): # Gamma(1+z)/sqrt(pi), z is half-integer.
    k=int(z+Q(1,2))
    if k>=0: return prod((Q(2*j+1,2) for j in range(k)),start=Q(1))
    return 1/prod(Q(2*j+1,2) for j in range(k,0))
def qtail(N,z): # normalized boundary multiplier with qtail(-1/2)=1
    k=int(z+Q(1,2)); base=N+Q(1,2)
    if k>=0:return prod(((base+j)/base for j in range(k)),start=Q(1))
    return 1/prod((base+j)/base for j in range(k,0))
def add_poly(a,b,scale=Q(1)):
    c=a.copy()
    for i,v in b.items(): c[i]=c.get(i,0)+scale*v
    return {i:v for i,v in c.items() if v}
def trans(poly,h,axis):
    out={}
    for ij,v in poly.items():
        for k in range(ij[axis]+1):
            pos=list(ij); pos[axis]=k; pos=tuple(pos)
            out[pos]=out.get(pos,0)+v*comb(ij[axis],k)*h**(ij[axis]-k)
    return {i:v for i,v in out.items() if v}
def deriv(poly,axis):
    out={}
    for ij,v in poly.items():
        if ij[axis]:
            pos=list(ij); pos[axis]-=1
            out[tuple(pos)]=v*ij[axis]
    return out
def eval_poly(poly,x,y):return sum((v*x**i*y**j for (i,j),v in poly.items()),Q(0))
def laurent_reduce(poly,c):
    out={}
    for (i,j),a in poly.items():out[i-j]=out.get(i-j,0)+a*c**j
    return {i:a for i,a in out.items() if a}
def minus_euler(poly):
    return {ij:v*(ij[0]-ij[1]) for ij,v in poly.items() if ij[0]!=ij[1] and v}
def prime_token(q):
    q=Q(q); assert q
    out={}
    for sign,v in [(1,abs(q.numerator)),(-1,q.denominator)]:
        p=2
        while p*p<=v:
            while v%p==0: v//=p;out[p]=out.get(p,0)+sign
            p+=1
        if v>1:out[v]=out.get(v,0)+sign
    return {p:e for p,e in out.items() if e}

def run():
    P=Q(1); M=Q(1); C=Q(1); H=Q(0)
    pc=(2,3,5,7,11,13,17,19,31,101)
    prime_rows=0; norm_rows=0; unit_cycle=0; ledger={}
    for n in range(1,513):
        a=Q(2*n+1,2*n); b=Q(2*n-1,2*n)
        P*=a;M*=b;C*=a*b;H+=Q(1,n)
        assert P*M==C==Q((2*n+1)*comb(2*n,n)**2,16**n)
        assert P/M==2*n+1
        c2=2*n.bit_count()-4*n
        assert vp(C,2)==c2
        unit=C*Q(2)**(-c2)
        assert unit.denominator%2 and unit.numerator%2
        assert unit.numerator*pow(unit.denominator,-1,8)%8==(2*n+1)%8
        unit_cycle+=1
        for p in pc:
            ap,bp=vp(a,p),vp(b,p);k=vp(a*b,p);l=vp(a/b,p)
            assert (k+l)%2==0 and ((k+l)//2,(k-l)//2)==(ap,bp)
            v1,v2=ledger.get(p,(0,0));ledger[p]=(v1+ap,v2+bp)
            assert ledger[p]==(vp(P,p),vp(M,p))
            assert vp(C,p)==vp_int(2*n+1,p)+2*carries(n,p)-(4*n if p==2 else 0)
            assert vp(P/M,p)==vp_int(2*n+1,p)
            assert vp_int(comb(2*n,n),p)==carries(n,p)
            prime_rows+=1
        norm_rows+=1
    half_rows=0; square_rows=0; cochain_rows=0
    for N in (1,2,3,4,5,8,13,21,32,64,127,256):
        H=sum((Q(1,n) for n in range(1,N+1)),Q(0))
        U,V=actual_F(N,Q(1,2),H),actual_F(N,Q(-1,2),H)
        cn=token_mul(U,V); on=token_div(U,V)
        base=N+Q(1,2)
        assert cn[1]==0 and on==(2*N+1,-H)
        for j in range(-16,17):
            z=Q(2*j+1,2)
            f=actual_F(N,z,H); f1=actual_F(N,z+1,H)
            assert token_div(f1,f)==shift(N,z,H)
            assert g(z+1)==(z+1)*g(z)
            assert qtail(N,z+1)==qtail(N,z)*(N+1+z)/base
            # square of normalized half-grid comparison; sign kept separately.
            expected=(base**int(2*z)*cn[0]/2*(qtail(N,z)/g(z))**2,-2*z*H)
            assert token_pow(f,2)==expected
            assert (f[0]>0)==(qtail(N,z)/g(z)>0)
            half_rows+=1
            neg=actual_F(N,-z,H); neg1=actual_F(N,-z-1,H)
            # Norm and ratio increments via opposite routes.
            assert token_div(token_mul(f1,neg1),token_mul(f,neg))==(-(z*(N+1+z))/((z+1)*(N-z)),Q(0))
            assert token_div(token_div(f1,neg1),token_div(f,neg))==(-((N+1+z)*(N-z))/(z*(z+1)),-2*H)
            square_rows+=2
            # Actual rational-exponent/arithmetic operands for path loops.
            for word in ("TRTR","RTRT","Tt","tT","RR","TRTtRT"):
                zz=z; v=(Q(1),Q(0))
                for a in word:
                    nz=zz+1 if a=="T" else zz-1 if a=="t" else -zz
                    step=shift(N,zz,H) if a=="T" else token_div((Q(1),Q(0)),shift(N,nz,H)) if a=="t" else token_div(actual_F(N,nz,H),actual_F(N,zz,H))
                    v=token_mul(v,step);zz=nz
                assert v==token_div(actual_F(N,zz,H),f)
                if word in ("TRTR","RTRT","Tt","tT","RR"):assert zz==z and v==(Q(1),Q(0))
                cochain_rows+=1
    # Norm quotient: anti Euler descends known norm relation, common Euler does not.
    norm_guard_rows=0; true_relation_controls=0
    for N in (1,2,3,5,8,13,21):
        c=Q((2*N+1)*comb(2*N,N)**2,16**N)
        J={(1,1):Q(1),(0,0):-c}
        assert laurent_reduce(J,c)=={} and laurent_reduce(minus_euler(J),c)=={}
        assert laurent_reduce({(1,1):Q(2)},c)=={0:2*c} # D_plus(J) nonzero
        for i,j in product(range(-4,5),repeat=2):
            rel={(i+1,j+1):Q(1),(i,j):-c}
            assert laurent_reduce(rel,c)=={} and laurent_reduce(minus_euler(rel),c)=={}
            poly={(i,j):Q(2),(i+1,j-1):Q(3)}
            base=laurent_reduce(poly,c)
            assert laurent_reduce(minus_euler(poly),c)=={a:a*t for a,t in base.items() if a*t}
            for q in (Q(2),Q(3,2),Q(7,5)):
                shifted={ij:v*q**(ij[0]-ij[1]) for ij,v in poly.items()}
                assert laurent_reduce(shifted,c)=={a:t*q**a for a,t in base.items()}
                norm_guard_rows+=1
        # Actual algebraic point on same norm: extra relation not preserved.
        u=Q(2);v=c/u
        assert u*v==c and (u-2)==0 and (3*u-2)!=0
        true_relation_controls+=1
    # SUCC log(1+Delta) extraction exact finite on fixed-degree rational polynomials.
    derivative_rows=0; ranks=[]
    for d in range(1,13):
        for i in range(d+1):
            poly={(i,d-i):Q(3), (0,0):Q(2)}
            for h in (Q(1),Q(-2),Q(3,5)):
                for axis in (0,1):
                    cur=poly;result={}
                    for k in range(1,d+1):
                        cur=add_poly(trans(cur,h,axis),cur,-1)
                        result=add_poly(result,cur,Q((-1)**(k+1),k)/h)
                    assert result==deriv(poly,axis)
                    assert not add_poly(trans(cur,h,axis),cur,-1)
                    derivative_rows+=1
    # Signed reflection gauge with arbitrary finite invisible jet order.
    gauge_checks=0
    for m in range(1,21):
        bs={j:prod(Q(-k*k,j*j-k*k) for k in range(1,m+1) if k!=j) for j in range(1,m+1)}
        for k in range(m):
            assert sum((b*j**(2*k) for j,b in bs.items()),Q(0))==(1 if k==0 else 0)
            gauge_checks+=1
        assert sum((b*j**(2*m) for j,b in bs.items()),Q(0))==(-1)**(m-1)*factorial(m)**2
    # Relative prime-token linear relations at finite prefixes.
    # Both exponential coordinates ±H/2 are exact rational, no reduction of e^r.
    token_rows=0
    for N in range(1,129):
        H=sum((Q(1,n) for n in range(1,N+1)),Q(0))
        a,b=actual_F(N,Q(1,2),H),actual_F(N,Q(-1,2),H)
        va,vb=prime_token(a[0]),prime_token(b[0])
        for i,j in product(range(-2,3),repeat=2):
            coords={p:i*va.get(p,0)+j*vb.get(p,0) for p in set(va)|set(vb)}
            assert ((i*a[1]+j*b[1]==0 and not any(coords.values()))==(i==j==0))
            token_rows+=1
    return {"native_marks":512,"exact_norm_ratio_prefixes":norm_rows,"valuation_and_kummer_rows":prime_rows,
            "normalized_dyadic_unit_cycle_checks":unit_cycle,"half_grid_shift_and_boundary_rows":half_rows,
            "norm_ratio_square_checks":square_rows,"signed_route_cochain_checks":cochain_rows,
            "known_norm_quotient_anti_translation_checks":norm_guard_rows,"extra_relation_hostile_points":true_relation_controls,
            "finite_newton_log_shift_checks":derivative_rows,"gauge_vanishing_moment_checks":gauge_checks,
            "finite_linear_prime_token_checks":token_rows,
            "scope":"Exact finite identity/quotient/carry tests. Analytic gauge changes original determinant source. No actual scalar relation-ideal transport, no reduction of e^r or arbitrary mixed period; no transcendence result."}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
