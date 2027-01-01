#!/usr/bin/env python3
"""Exact local elliptic/aperture research probes. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from pathlib import Path
import json

def mm(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def mp(A,k):
    R=eye(len(A))
    for _ in range(k): R=mm(R,A)
    return R
def floor(x):return x.numerator//x.denominator
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def plus(a,b):return(a[0]+b[0],a[1]+b[1])
def sub(a,b):return(a[0]-b[0],a[1]-b[1])
def pi_pow(j):
    a=(1,0)
    for _ in range(j):a=mul(a,(1,1))
    return a
def div_pi(a):
    x,y=a
    assert (x+y)%2==0
    return ((x+y)//2,(y-x)//2)
def digits(a,j):
    d=[];r=a
    for _ in range(j):
        e=(r[0]+r[1])%2;d.append(e);r=div_pi((r[0]-e,r[1]))
    return tuple(d),r
def recode(ds,carry):
    v=carry
    for e in reversed(ds):v=plus((e,0),mul((1,1),v))
    return v
def val(a,j):
    k=0
    while k<j and (a[0]+a[1])%2==0:a=div_pi(a);k+=1
    return k
def order_v(a,j):
    for k in range(j+1):
        if val((a[0]*2**k,a[1]*2**k),j)==j:return 2**k
    raise AssertionError('bad order')
def roots_trace(j,x):
    q=2**j;return q*(x%q==0)-(q//2)*(x%(q//2)==0)
def shell(j,a):return 2**j*(val(a,j)==j)-2**(j-1)*(val(a,j-1)==j-1)
def chars(j):
    return [recode(ds,(0,0)) for ds in product([0,1],repeat=j)]
def exponent(j,t,z):
    # Re(t*z/pi^j) is a rational character argument; reduce in root order 2^ceil(j/2).
    a,b=mul(t,z);c,d=pi_pow(j)
    u=F(a*c+b*d,c*c+d*d);q=2**((j+1)//2)
    v=u*q; assert v.denominator==1
    return int(v)%q
def primitive(j):
    return [a for a in chars(j) if (a[0]+a[1])%2]
def trace_from_exps(exps,q):
    # root order q power of two: exact signed cyclotomic coefficient vector
    n=q//2; a=[0]*n
    for v in exps:a[v%n]+=1 if v<n else -1
    assert not any(a[1:])
    return a[0]
def poly_mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
      for j,y in enumerate(b):r[i+j]+=x*y
    return r
def poly_pow(a,k):
    r=[1]
    for _ in range(k):r=poly_mul(r,a)
    return r
def shell_poly(k,x):
    q=2**k
    if x%q==0:return poly_pow([1,-1],q//2)
    r=0
    while x%2==0:r+=1;x//=2
    return poly_pow([1]+[0]*(2**(k-r-1)-1)+[1],2**r)
def translation_poly(k,x):
    q=2**k;g=gcd(q,x);return poly_pow([1]+[0]*(q//g-1)+[-1],g)

class Field:
    """Exact F_p or F_p[i] for inert prime p. Pair representation."""
    def __init__(self,p,extension):self.p=p;self.ext=extension
    def n(self,x):return (x%self.p,0)
    def add(self,a,b):return ((a[0]+b[0])%self.p,(a[1]+b[1])%self.p)
    def neg(self,a):return((-a[0])%self.p,(-a[1])%self.p)
    def sub(self,a,b):return self.add(a,self.neg(b))
    def mul(self,a,b):
        p=self.p; return ((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    def inv(self,a):
        p=self.p;d=pow((a[0]**2+a[1]**2)%p,-1,p);return(a[0]*d%p,-a[1]*d%p)
    def div(self,a,b):return self.mul(a,self.inv(b))
    def power(self,a,k):
        o=self.n(1)
        while k:
            if k&1:o=self.mul(o,a)
            a=self.mul(a,a);k//=2
        return o
    def elems(self):return list(product(range(self.p),range(self.p) if self.ext else [0]))
    def points(self,twist=1):
        # curve y^2=x^3-twist^2 x, standard quadratic twist
        roots={}
        for y in self.elems():roots.setdefault(self.mul(y,y),[]).append(y)
        return [None]+[(x,y) for x in self.elems() for y in roots.get(self.sub(self.power(x,3),self.mul(self.n(twist**2),x)),[])]
    def addpt(self,P,Q):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q
        if x==u and self.add(y,v)==self.n(0):return None
        if x==u:m=self.div(self.sub(self.mul(self.n(3),self.mul(x,x)),self.n(1)),self.mul(self.n(2),y))
        else:m=self.div(self.sub(v,y),self.sub(u,x))
        X=self.sub(self.sub(self.mul(m,m),x),u);Y=self.sub(self.mul(m,self.sub(x,X)),y)
        return (X,Y)
    def times(self,P,n):
        R=None
        while n:
            if n&1:R=self.addpt(R,P)
            P=self.addpt(P,P);n//=2
        return R
    def irot(self,P,i):return None if P is None else(self.neg(P[0]),self.mul(i,P[1]))
    def pi(self,P,i):return self.addpt(P,self.irot(P,i))
    def chi(self,P):
        if P is None:return 1
        x,_=P
        if x==self.n(0):return -1 if self.p%4==3 else 1
        return 1 if pow(x[0],(self.p-1)//2,self.p)==1 else -1
    def frob(self,P):return None if P is None else tuple(self.power(v,self.p) for v in P)
def compiler():
    C=[[F(0),F(1,2)],[F(1),F(0)]]
    D=[[F(1,2),F(-1,2)],[F(1,2),F(1,2)]]
    J=[[2*D[i][j]-eye(2)[i][j] for j in range(2)] for i in range(2)]
    assert mm(J,J)==[[-v for v in row] for row in eye(2)]
    for T in [C,D]:assert mp(T,8)==[[v/16 for v in row] for row in eye(2)]
    c=[-mp(C,m)[1][0]/8 for m in range(8)];d=[mp(D,m)[0][0]/4 for m in range(8)]
    assert [a+b for a,b in zip(c,d)]==list(map(F,[F(1,4),0,0,F(-1,8),F(-1,16),F(-1,16),0,0]))
    return c,d
def lane(c,n):return 16*sum(v/F(8*(n-1)+m+1) for m,v in enumerate(c))
def raw(n):return 4/F(8*n-7)-2/F(8*n-4)-1/F(8*n-3)-1/F(8*n-2)
def source(N,k,c,d):
    M=2**k;A=B=U=F(0);D=1;rows=[];prev=None
    for n in range(N+1):
        f,g=(lane(c,n),lane(d,n)) if n else (F(0),F(0))
        if n:
            assert f+g==raw(n)
            A=16*A+f;B=16*B+g;U=16*U+raw(n);D=lcm(D,raw(n).denominator)
        assert A+B==U
        qa,qb=floor(M*A),floor(M*B);ta,tb=M*A-qa,M*B-qb
        eps=floor(ta+tb);Q=floor(M*U);z=(qa,qb+eps)
        assert eps in (0,1) and Q==sum(z)
        dig,carry=digits(z,2*k);assert recode(dig,carry)==z
        R=M*D*U-D*Q
        assert (D*U).denominator==R.denominator==1 and D%2==1 and 0<=R<D
        assert (-int(R)*pow(D,-1,M))%M==Q%M
        def completed(X,coef,K=6):
            low=X+sum(F(16)**(-h)*lane(coef,n+h) for h in range(1,K+1))
            radius=16*sum(abs(v) for v in coef)*F(16)**(-K)/F(15*(8*(n+K+1)-7))
            return low-radius,low+radius
        ai=completed(A,c);bi=completed(B,d);total=(ai[0]+bi[0],ai[1]+bi[1])
        cw=floor(M*total[0])%M if floor(M*total[0])==floor(M*total[1]) else None
        poles=[(8*n-7,4),(8*n-4,-2),(8*n-3,-1),(8*n-2,-1)] if n else []
        row=dict(n=n,A=str(A),B=str(B),U=str(U),f=str(f),g=str(g),qa=qa,qb=qb,eps=eps,Q=Q,z=z,digits=dig,carry=carry,theta=[str(ta),str(tb)],native_D=D,native_R=int(R),four_poles=poles,completion_A=list(map(str,ai)),completion_B=list(map(str,bi)),completion_sum=list(map(str,total)),completion_word=cw)
        if prev:
            x=floor(16*F(prev['theta'][0])+M*f);y=floor(16*F(prev['theta'][1])+M*g)
            K=(x,y+eps-16*prev['eps'])
            assert z==plus(mul((16,0),tuple(prev['z'])),K)
            row['gaussian_impulse']=K
        rows.append(row);prev=row
    return rows

def main():
    counts={};mut={};c,d=compiler()
    # Literal first-force calibration from ELLIPTICA SPECTRALIS.
    assert lane(c,1)==F(-131,96) and lane(d,1)==F(2159,480)
    assert lane(c,1)*lane(d,2)-lane(c,2)*lane(d,1)==F(489731,561600)
    mut['drop_lane_changes_original_force']=lane(d,1)!=raw(1)
    # Gaussian digits, exact characters, and the doubled depth / determinant factor law.
    n=0; charcases=0
    for j in range(1,9):
        k=(j+1)//2;q=2**k; ps=primitive(j)
        assert len(ps)==2**(j-1)
        if j==2:assert max(order_v(t,j) for t in chars(j))==2
        for x in range(-q,2*q):
            a=(x,0)
            assert val(a,j)==min(j,2*((abs(x)&-abs(x)).bit_length()-1)) if x else val(a,j)==j
            expected=2**(k-1)*roots_trace(k,x) if j%2 else 2**(2*k-1)*(x%q==0)
            assert shell(j,a)==expected
            exps=[exponent(j,t,a) for t in ps]
            assert trace_from_exps(exps,q)==expected
            # Compare every primitive elliptic character on the integer rail against repeated native characters:
            ref=[e*x%q for e in (range(1,q,2) if j%2 else range(q)) for _ in range(2**(k-1))]
            assert sorted(exps)==sorted(ref)
            for m in range(1,5):assert trace_from_exps([(m*e)%q for e in exps],q)==shell(j,(m*x,0))
            # Determinant form: odd shell P^multiplicity, even full cyclic determinant^multiplicity
            poly=poly_pow(shell_poly(k,x) if j%2 else translation_poly(k,x),2**(k-1))
            assert -poly[1]==expected
            charcases+=1
        for a,b in product(range(-10,11),repeat=2):
            ds,r=digits((a,b),j);assert recode(ds,r)==(a,b)
            # sum quotient factorization at odd AND even cut
            if val((a,b),j)==j:assert (a+b)%q==0
            n+=1
    counts['gaussian_digit_carry_cases']=n;counts['primitive_character_multiset_cases']=charcases
    # All characters on every small genuine 2D Gaussian aperture, not just integer rail.
    gcount=0;haar=0
    for j in range(1,8):
        q=2**((j+1)//2); all_z=chars(j); ps=primitive(j); fibers={}
        for z in all_z:
            exps=[exponent(j,t,z) for t in ps]
            assert trace_from_exps(exps,q)==shell(j,z)
            low=digits(z,j-1)[0];fibers.setdefault(low,[]).append(z)
            gcount+=1
        for zs in fibers.values():
            assert len(zs)==2
            a,b=zs; x=F(a[0]+3*a[1]);y=F(b[0]+3*b[1]);avg=(x+y)/2;detail=(x-y)/2
            assert avg+detail==x and avg-detail==y and (x*x+y*y)/2==avg*avg+detail*detail
            assert val(sub(a,b),j-1)==j-1 and val(sub(a,b),j)<j
            haar+=1
    counts['full_gaussian_primitive_shell_cases']=gcount;counts['exact_two_sheet_haar_parseval_cases']=haar
    mut['cyclic_four_refuted']=max(order_v(t,2) for t in chars(2))==2
    mut['sum_quotient_noninjective']=val((1,-1),4)<4 and (1-1)%4==0
    # Sum + rotated contrast is index two over the binary aperture, not an invertible
    # replacement of the paired coordinates; retaining the first-lane high bit resolves it.
    n=0
    for k in range(1,9):
        q=2**k; fibers={}
        for a,b in product(range(q),repeat=2):
            s0,d0=(a+b)%q,(b-a)%q
            fibers.setdefault((s0,d0),[]).append((a,b))
            n+=1
        assert len(fibers)==q*q//2
        for (s0,d0),pts in fibers.items():
            assert (s0-d0)%2==0 and len(pts)==2
            a,b=pts[0]
            assert ((a+q//2)%q,(b+q//2)%q) in pts and len({x//(q//2) for x,y in pts})==2
    counts['sum_rotated_contrast_residues']=n
    mut['two_chiral_reads_need_deck_bit']=True
    # Actual finite curve group law, chi character, 1+i endomorphism and Frobenius.
    finite=[];n=0;chars_n=0
    for p in [3,5,7,11,13,17,19,29,31,37,41,43]:
        Fp=Field(p,False);P=Fp.points();T0=(Fp.n(0),Fp.n(0));Tp=(Fp.n(1),Fp.n(0));Tm=(Fp.n(-1),Fp.n(0))
        assert Fp.addpt(Tp,Tm)==T0
        for a,b in product(P,repeat=2):
            assert Fp.chi(Fp.addpt(a,b))==Fp.chi(a)*Fp.chi(b);chars_n+=1
        doubles={Fp.times(a,2) for a in P}
        assert (T0 in doubles)==(p%4==1)
        assert Fp.chi(Tp)==1 and Fp.chi(Tm)==(1 if p%4==1 else -1)
        if p%4==3:assert len(P)==p+1
        # For split primes check over Fp; for inert primes over quadratic extension.
        X=Field(p,p%4==3)
        i=(0,1) if X.ext else X.n(next(a for a in range(p) if a*a%p==p-1))
        pts=X.points()
        for a in pts:
            assert X.irot(X.irot(a,i),i)==(None if a is None else (a[0],X.neg(a[1])))
            assert X.pi(X.pi(a,i),i)==X.irot(X.times(a,2),i)
            conj_i=X.power(i,p)
            assert X.frob(X.pi(a,i))==X.pi(X.frob(a),conj_i)
            n+=1
        ker=[a for a in pts if X.pi(a,i) is None]
        assert len(ker)==2
        ker2=[a for a in pts if X.pi(X.pi(a,i),i) is None]
        assert len(ker2)==4
        # Over Fp² or Fp only assert actual observed rational kernel sizes beyond 2.
        sizes=[]
        for j in range(1,7):
            K=[]
            for a in pts:
                b=a
                for _ in range(j):b=X.pi(b,i)
                if b is None:K.append(a)
            assert len(K)<=2**j
            sizes.append(len(K))
        finite.append(dict(p=p,base_points=len(P),extension=X.ext,points=len(pts),chi_Tminus=Fp.chi(Tm),T0_is_double=T0 in doubles,rational_pi_kernel_sizes=sizes))
    counts['finite_curve_point_cm_checks']=n;counts['finite_component_character_pairs']=chars_n
    mut['positive_twist_changes_finite_count']=len(Field(5,False).points(1))!=len(Field(5,False).points(2))
    assert mut['positive_twist_changes_finite_count']
    # Actual Gaussian two-lane arithmetic. Keep all raw, signed packet and seam records.
    windows=[];N=96; cnt=0;seams=0;witnesses=[];paircount=0
    for k,lo,hi in [(4,1,17),(4,45,65),(8,16,32),(8,72,96)]:
        rows=source(N,k,c,d);cnt+=N
        seams+=sum(r['eps'] for r in rows[lo:hi])
        Q=2**k;hist={'pairs':0,'sum_equal':0,'odd_equal':0,'even_equal':0,'sum_equal_odd_distinguished_transverse':0}
        pairs=[]
        for a in rows[lo:hi]:
            for b in rows[a['n']+3:hi]:
                z=sub(tuple(a['z']),tuple(b['z']));x=a['Q']-b['Q']
                assert sum(z)==x
                det=b['native_D']*a['native_R']-a['native_D']*b['native_R']
                assert (-det*pow(a['native_D']*b['native_D'],-1,Q))%Q==x%Q
                # Fixed primitive torsion direction (1,-1); alternating determinant
                # is the actual native sum character. This is a coordinate probe,
                # not a numerical implementation of the classical Weil pairing.
                assert ((1*z[1]-(-1)*z[0]))%Q==x%Q
                m=x%Q==0;o=val(z,2*k-1)==2*k-1;e=val(z,2*k)==2*k
                assert int(e)<=int(o)<=int(m)
                hist['pairs']+=1;hist['sum_equal']+=m;hist['odd_equal']+=o;hist['even_equal']+=e;hist['sum_equal_odd_distinguished_transverse']+=m and not o
                # direct pullback of native primitive chars from sum quotient:
                # x = sum(z) on full integers with seam; each inclusion counts only one char per lower shell.
                for j in range(1,k+1):
                    assert roots_trace(j,x)==2**j*(sum(z)%2**j==0)-2**(j-1)*(sum(z)%2**(j-1)==0)
                pairs.append(dict(a=a['n'],b=b['n'],z=z,x=x,sum_equal=m,odd_equal=o,even_equal=e))
                if m and not o and len(witnesses)<5:witnesses.append(dict(k=k,a=a['n'],b=b['n'],z=z,x=x))
                paircount+=1
        windows.append(dict(k=k,lo=lo,hi=hi,histogram=hist,rows=rows,pairs=pairs))
    assert seams>0 and witnesses
    mut['omitting_seam_changes_actual_word']=any(r['eps'] for w in windows for r in w['rows'])
    mut['joint_equality_is_not_sum_equality']=bool(witnesses)
    counts['literal_bbp_two_lane_ticks_in_four_replays']=cnt;counts['literal_bbp_marked_pairs']=paircount
    result=dict(status='PASS',counts=counts,mutation_controls=mut,compiler={'C':[str(x) for x in c],'D':[str(x) for x in d]},finite_fields=finite,actual_sum_collision_witnesses=witnesses,windows=windows)
    assert all(mut.values())
    Path(__file__).with_name('receipt.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='windows'},indent=2))
if __name__=='__main__':main()
