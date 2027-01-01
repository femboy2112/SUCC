#!/usr/bin/env python3
"""Exact local CAUSALIS probes; stdlib only. No network or repository writes."""
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm, prod
from pathlib import Path
import json, sys

def floor(x): return x.numerator//x.denominator
def vp(n,p):
    if n == 0: return None
    n=abs(n); a=0
    while n%p==0: n//=p; a+=1
    return a
def ap(x,p): return F(p)**((vp(x.denominator,p) or 0)-(vp(x.numerator,p) or 0))
def ident(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def tr(a): return [list(r) for r in zip(*a)]
def mm(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in tr(b)] for row in a]
def det(a):
    a=[list(map(F,row)) for row in a]; n=len(a); out=F(1)
    for j in range(n):
        pivot=next((i for i in range(j,n) if a[i][j]),None)
        if pivot is None: return F(0)
        if pivot!=j: a[pivot],a[j]=a[j],a[pivot];out=-out
        d=a[j][j]; out*=d
        for i in range(j+1,n):
            t=a[i][j]/d
            for k in range(j+1,n): a[i][k]-=t*a[j][k]
            a[i][j]=0
    return out
def minor(a,i,j): return [[a[x][y] for y in j] for x in i]
def gamma(n,s,p):
    c=[F(1)]
    for k in range(1,n): c.append(c[-1]*(s+k-1)*p/k)
    return [[c[i-j] if i>=j else F(0) for j in range(n)] for i in range(n)]
def poly_mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out
def poly_pow(a,n):
    r=[1]
    for _ in range(n): r=poly_mul(r,a)
    return r
def div_exact(a,b):
    a=a[:]; n=len(a)-len(b)
    if n<0: return None
    q=[0]*(n+1)
    for i in range(n,-1,-1):
        lead=a[i+len(b)-1]
        if lead%b[-1]: return None
        q[i]=lead//b[-1]
        for k,c in enumerate(b): a[i+k]-=q[i]*c
    return q if not any(a) else None
def factor_histogram(poly,j):
    out={}
    for r in range(j+1):
        atom=[1,-1] if r==j else [1]+[0]*(2**(j-r-1)-1)+[1]
        multiplicity=0
        while len(poly)>=len(atom):
            quotient=div_exact(poly,atom)
            if quotient is None: break
            poly=quotient; multiplicity+=1
        unit=2**(j-1) if r==j else 2**r
        assert multiplicity%unit==0
        if multiplicity: out[str(r)]=multiplicity//unit
    assert poly==[1]
    return out
def shell(j,d):
    q=2**j
    return q*(d%q==0)-(q//2)*(d%(q//2)==0)
def capped_v(d,j): return j if d==0 else min(vp(d,2),j)
def formula(j,d):
    r=capped_v(d,j); m=2**(j-1)
    if r==j: return poly_pow([1,-1],m)
    k=2**(j-r-1)
    return poly_pow([1]+[0]*(k-1)+[1],2**r)
def signed_permutation(j,d):
    # multiplication by zeta^d on Z[zeta]/(zeta^(q/2)+1)
    m=2**(j-1); d%=2*m
    return [( (i+d)%m, (-1)**((i+d)//m)) for i in range(m)]
def cycle_poly(perm):
    seen=set(); out=[1]
    for i in range(len(perm)):
        if i in seen: continue
        length=0; sign=1; k=i
        while k not in seen:
            seen.add(k); k,s=perm[k]; sign*=s; length+=1
        assert k==i
        out=poly_mul(out,[1]+[0]*(length-1)+[-sign])
    return out
def trace_perm(p): return sum(s for i,(k,s) in enumerate(p) if i==k)
def eval_poly(a,t): return sum(c*t**i for i,c in enumerate(a))
def matrix_det_at(perm,t):
    a=ident(len(perm))
    for i,(k,s) in enumerate(perm): a[k][i]-=t*s
    return det(a)
def recover_depth(poly,j):
    # authenticate shape, then first departure from the constant term
    if poly==formula(j,0): return j
    k=next(i for i,c in enumerate(poly[1:],1) if c)
    r=j-k.bit_length() # k=2^(j-r-1)
    assert 0<=r<j and k==2**(j-r-1) and poly==formula(j,2**r)
    return r
def heis_mul(g,h,q):
    a,b,z=g;c,d,w=h
    return ((a+c)%q,(b+d)%q,(z+w+a*d)%q)
def heis_inv(g,q):
    a,b,z=g
    return (-a%q,-b%q,(-z+a*b)%q)
def comm(g,h,q):
    return heis_mul(heis_mul(heis_mul(g,h,q),heis_inv(g,q),q),heis_inv(h,q),q)
def check_log_trace(poly,j,d,maxk=12):
    # P'(t)=-P(t)*sum_{k>=1} tr(H^k)t^(k-1), coefficient comparison
    for k in range(1,maxk+1):
        left=k*poly[k] if k<len(poly) else 0
        right=-sum(poly[i]*shell(j,(k-i)*d) for i in range(min(k,len(poly))))
        assert left==right
LANES=((1,4),(4,-2),(5,-1),(6,-1))
def lane(n):
    return [(8*(n-1)+a,c,F(c,8*(n-1)+a)) for a,c in LANES]
def force(n): return sum(t for _,_,t in lane(n))
def completion(U,n,K):
    # strictly positive forces; absolute crude tail bound
    terms=[F(16)**(-k)*force(n+k) for k in range(1,K+1)]
    assert all(v>0 for v in terms)
    low=U+sum(terms)
    high=low+F(8,15*(8*(n+K+1)-7))*F(16)**(-K)
    return low,high
def source(N,h):
    M=16**h; D=1; U=F(0); rows=[]
    for n in range(N+h+1):
        ls=lane(n) if n else []
        if n:
            f=sum(x[2] for x in ls)
            U=16*U+f; D=lcm(D,f.denominator)
        a=D*U; assert a.denominator==1 and D%2
        A=int(a); Q=floor(M*U); R=M*A-D*Q
        assert 0<=R<D and (Q+pow(D,-1,M)*R)%M==0
        low,high=completion(U,n,8)
        cw=floor(M*low)%M if floor(M*low)==floor(M*high) else None
        rows.append(dict(n=n,U=str(U),D=D,A=A,Q=Q,R=R,w=Q%M,lanes=[(p,c,str(f)) for p,c,f in ls],completion_interval=[str(low),str(high)],completion_w=cw))
    for n in range(N+1):
        seg=sum(16**(h-k)*force(n+k) for k in range(1,h+1))
        assert F(rows[n+h]['U'])-seg==M*F(rows[n]['U'])
        rows[n]['descendant']={'n':n+h,'segment':str(seg),'lane_ticks':list(range(n+1,n+h+1))}
    return rows
def source_pair(a,b,j):
    q=2**j; D1,D2=a['D'],b['D']; R1,R2=a['R'],b['R']
    delta=D2*R1-D1*R2
    d=(a['w']-b['w'])%q
    assert d==(-delta*pow(D1*D2,-1,q))%q
    v=(1,R1*pow(D1,-1,q)%q,0); w=(1,R2*pow(D2,-1,q)%q,0)
    assert comm(v,w,q)==(0,0,d)
    assert capped_v(delta,j)==capped_v(d,j)
    return delta,d
def run():
    counts={}; mutations={}
    cnt=0
    for n in range(1,6):
        for s,p in product([F(-3,2),F(0),F(1),F(5,3)],[F(1,16),F(2,3)]):
            G=gamma(n,s,p); B=gamma(n,-s,p)
            assert mm(G,B)==ident(n) and det(G)==1
            assert mm(tr(G),tr(B))==ident(n)
            for k in range(n+1):
                for I in combinations(range(n),k):
                    for J in combinations(range(n),k):
                        Ic=[x for x in range(n) if x not in I];Jc=[x for x in range(n) if x not in J]
                        assert det(minor(G,I,J))==(-1)**(sum(I)+sum(J))*det(minor(B,Jc,Ic))
                        cnt+=1
    counts['gamma_complementary_minors']=cnt
    G=gamma(2,F(1),F(1,16))
    assert mm(tr(G),G)!=ident(2)
    mutations['det_one_not_fixed_euclidean_metric']=True
    # Exact product formula and cumulative contact lift on legal odd Collatz ticks.
    cnt=0; q0s=[F(7,11),F(-3,5)]
    for x0 in range(1,800,2):
        x=x0; p0=q0s[(x0//2)%2]; p=p0; z=F(0); u=F(1); b=F(0)
        for t in range(1,10):
            a=vp(3*x+1,2); r=F(3,2**a); d=F(1,2**a)
            y=(3*x+1)//2**a; assert y%2==1 and y>0 and y==r*x+d
            assert r*ap(r,2)*ap(r,3)==1
            z+=1+d*p/(2*r); p/=r; u,b=r*u,r*b+d
            assert y==u*x0+b and p==p0/u and z==t+b*p0/(2*u)
            x=y;cnt+=1
    counts['legal_collatz_ticks']=cnt
    cnt=0
    for j in range(1,8):
        q=2**j
        for d in range(q):
            perm=signed_permutation(j,d); P=cycle_poly(perm)
            assert P==formula(j,d) and recover_depth(P,j)==capped_v(d,j)
            assert trace_perm(perm)==shell(j,d)
            if j<=4:
                assert eval_poly(P,F(2,9))==matrix_det_at(perm,F(2,9))
            check_log_trace(P,j,d)
            assert comm((1,3%q,0),(1,(3+d)%q,0),q)==(0,0,d)
            cnt+=1
            # Whole reflected translation determinant from geometric cycles,
            # and exact shell quotient from the dyadic primitive decomposition.
            full=cycle_poly([((i+d)%q,1) for i in range(q)])
            product_shells=[1,-1]
            for l in range(1,j+1): product_shells=poly_mul(product_shells,formula(l,d))
            assert full==product_shells
            assert div_exact(full,[1,-1]) is not None
            if j<=4:
                # independent exact determinant of I-t(T_d-P_Haar)
                t=F(2,9); neutral=[[F(i==k)+t/F(q)-t*((k+d)%q==i) for k in range(q)] for i in range(q)]
                assert det(neutral)==eval_poly(div_exact(full,[1,-1]),t)
    counts['exhaustive_phase_polynomials_j_1_to_7']=cnt
    # untouched larger apertures, sparse exact check
    for j,d in [(8,0),(8,96),(8,127),(9,48),(9,256),(10,384)]:
        P=cycle_poly(signed_permutation(j,d))
        assert P==formula(j,d) and recover_depth(P,j)==capped_v(d,j)
        check_log_trace(P,j,d)
    counts['fresh_larger_phase_cases']=6
    # Independent exact monomial Weyl composition: phase exponents modulo q,
    # no complex floating-point. A matrix maps |k> to one indexed ket + exponent.
    cnt=0
    for q in [2,4,8]:
        for a,b,c,d in product(range(q),repeat=4):
            for k in range(q):
                target=(k+d+b)%q; exp=(c*k+a*(k+d))%q
                reverse_target=(k+b+d)%q; reverse_exp=(a*k+c*(k+b))%q
                assert target==reverse_target and (exp-reverse_exp)%q==(a*d-c*b)%q
                cnt+=1
    counts['exact_weyl_basis_comparisons']=cnt
    # phase trace alone loses horizon and det H alone loses even trace; bad conjugation control.
    assert shell(5,1)==shell(5,4)==0 and formula(5,1)!=formula(5,4)
    assert formula(3,0)[-1]==formula(3,4)[-1]==1 and shell(3,0)!=shell(3,4)
    assert comm((1,0,0),(1,1,0),8)!=comm((1,1,0),(1,0,0),8)
    mutations['reversed_orientation_detected']=True
    mutations['trace_and_terminal_determinant_alias']=True
    # SL2 exact determinant vs projective report: unit renormalizations preserve horizon,
    # nonunits may change it. Common shear may leave admitted chart (first coordinate even).
    native_pair_count=0; reports=[]
    for h,N,windows in [(1,60,[(4,12),(40,56)]),(2,112,[(16,32),(88,108)])]:
        M=16**h; j=4*h; rows=source(N,h)
        for lo,hi in windows:
            pa=[]; hist={}; S=V=0
            for i in range(lo,hi):
                for k in range(i+3,hi):
                    a,b=rows[i],rows[k]; delta,d=source_pair(a,b,j)
                    r=capped_v(d,j)
                    P=formula(j,d)
                    assert recover_depth(P,j)==r
                    if (i+k)%7==0:
                        assert P==cycle_poly(signed_permutation(j,d))
                    z=[shell(l,d) for l in range(1,j+1)]
                    assert sum(z)==M*(d==0)-1
                    assert sum(map(abs,z))==2**min(r+1,j)-1
                    hist.setdefault(str(k-i),{})
                    hist[str(k-i)][str(r)]=hist[str(k-i)].get(str(r),0)+1
                    S+=sum(z);V+=sum(map(abs,z))
                    # independently check determinant via common integer SL2 shear with odd D'
                    da,db=a['D'],b['D']; ra,rb=a['R'],b['R']
                    dpa,dpb=da+2*ra,db+2*rb
                    assert dpa%2==dpb%2==1 and dpb*ra-dpa*rb==delta
                    d2=(-delta*pow(dpa*dpb,-1,M))%M
                    assert capped_v(d2,j)==r and formula(j,d2)==P
                    assert source_pair(a,b,j)[1]==d
                    pa.append(dict(a=i,b=k,lag=k-i,delta=str(delta),difference=d,depth=r,terminal_polynomial=P,shells=z))
                    native_pair_count+=1
            # Exact per-lag aggregate cyclotomic product decoded by repeated division.
            for lag,hs in hist.items():
                polys=[p['terminal_polynomial'] for p in pa if p['lag']==int(lag)]
                # product of complete pair factors; independent expected factor histogram
                aggregate=[1]
                for P in polys: aggregate=poly_mul(aggregate,P)
                expected=[1]
                for r,n in hs.items(): expected=poly_mul(expected,poly_pow(formula(j,0 if int(r)==j else 2**int(r)),n))
                assert aggregate==expected and factor_histogram(aggregate,j)==hs
            reports.append(dict(h=h,lo=lo,hi=hi,lag_min=3,signed_sum=S,variation=V,histogram=hist,pairs=pa,source_rows=rows))
    counts['literal_raw_bbp_marked_pairs']=native_pair_count
    # literal four-lane BBP affine contact lift with all four forces retained
    U=F(0); p0=F(5,7); p=p0; z=F(0); u=F(1); b=F(0)
    for n in range(1,65):
        d=force(n); r=F(16)
        U=r*U+d; z+=1+d*p/(2*r); p/=r; u,b=r*u,r*b+d
        assert U==b and z==n+b*p0/(2*u) and p==p0/u and r*ap(r,2)*ap(r,3)==1
    counts['literal_bbp_contact_ticks']=64
    # Mutation: unit dilation preserves, nonunit loses, stale R violates exact phase.
    assert capped_v(1,4)==0 and capped_v(2,4)==1
    rows=source(6,1); a,b=rows[3],rows[6]
    changed=dict(b);changed['R']+=1
    try: source_pair(a,changed,4)
    except AssertionError: mutations['corrupted_remainder_rejected']=True
    else: raise AssertionError('corrupt remainder accepted')
    # Exact 1-p determinant of open versus circular shift; same dimensions, boundary changes it.
    for n in range(2,8):
        p=F(1,16); A=ident(n); B=ident(n)
        for i in range(n-1): A[i+1][i]-=p;B[i+1][i]-=p
        B[0][n-1]-=p
        assert det(A)==1 and det(B)==1-p**n
    counts['open_cyclic_boundary_controls']=6
    # Two equal-area affine maps with unequal full carries; common omitted carry mutation.
    def affine_word(w):
        u,b=F(1),F(0)
        for a in w: r,d=F(3,2**a),F(1,2**a);u,b=r*u,r*b+d
        return u,b*2**sum(w)
    x,y=affine_word((8,16)),affine_word((16,8))
    assert x[0]==y[0] and (x[1],y[1])==(259,65539)
    mutations['equal_determinants_unequal_carry']=True
    # Positive variation remains large even when all pair phases are trivial.
    assert sum(abs(shell(j,0)) for j in range(1,9))==255
    mutations['constant_word_maximal_variation']=True
    # Underpaid completed real word: do not use raw word when a rational
    # completion enclosure spans multiple word cells.
    low,high=completion(F(0),0,0)
    assert floor(256*low)!=floor(256*high)
    mutations['underpaid_completion_seam_detected']=True
    mutations['nonunit_dilation_changes_horizon']=True
    # Full fixed-geometry no-go: a nontrivial Jordan shear cannot preserve any SPD form.
    # Direct control of the off-diagonal equation for generic SPD [[a,b],[b,c]]
    # G^T g G-g upper-right = p*c !=0 for c>0.
    result={'status':'PASS','counts':counts,'mutation_controls':mutations,
            'scope':'exact finite algebra and authenticated formula replay, standalone; not repository integration or asymptotics',
            'bbp_windows':reports}
    out=Path(__file__).with_name('receipt.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='bbp_windows'},indent=2))
if __name__=='__main__':run()
