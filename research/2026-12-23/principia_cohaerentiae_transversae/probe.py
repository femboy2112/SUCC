"""Exact reciprocal-coordinate Gram, square-index carry and native clock.
No floating point, fitted data, zero locations or external proof."""
from fractions import Fraction as Q
from math import isqrt,lcm
from pathlib import Path
import importlib.util,json

p=Path(__file__).resolve().parents[1]/"principia_aperturae_criticae"/"probe.py"
sp=importlib.util.spec_from_file_location("critical_parent",p)
AC=importlib.util.module_from_spec(sp);sp.loader.exec_module(AC)
TP=AC.TP;CO=AC.CO
I=AC.interval;add=AC.add;sub=AC.sub;scale=AC.scale;mul=AC.mul
grid=AC.grid;ungrid=AC.ungrid;log=AC.log

def ceil_sqrt_point(x):
    x=Q(x)
    k=isqrt(x.numerator//x.denominator)
    return k*k if Q(k*k)==x else (k+1)**2

def rounded(n,q=2):
    b=ceil_sqrt_point(n);c=ceil_sqrt_point(q*n)
    return b,c,Q(c,b)

def power_inv(x,a):
    """Exact on integer exponents, and half-integers at square knots."""
    x=Q(x);a=Q(a)
    if a.denominator==1:return x**(-a.numerator)
    if a.denominator==2:
        n,d=isqrt(x.numerator),isqrt(x.denominator)
        if n*n==x.numerator and d*d==x.denominator:return Q(d,n)**a.numerator
    raise ValueError("not an exact rational knot for exponent")

def step_kernel(p,q,a=Q(1),X=None):
    b,c,r=p;B,C,s=q
    def integ(t):
        if X is not None and t>=X:return Q(0)
        return (power_inv(t,a)-(power_inv(X,a) if X is not None else 0))/a
    return integ(max(b,B))-r*integ(max(c,B))-s*integ(max(b,C))+r*s*integ(max(c,C))

def gram_closed(p,q,a=Q(1)):
    b,c,r=p;B,C,s=q
    if b>B:return gram_closed(q,p,a)
    if c>C:raise ValueError("monotone knots required")
    return (power_inv(B,a)-r*power_inv(max(c,B),a)+(r-1)*s*power_inv(C,a))/a

def brute_gram(p,q,a=Q(1),X=None):
    """Independent interval sweep, including completed tail."""
    b,c,r=p;B,C,s=q
    knots=sorted({b,c,B,C}|({X} if X is not None else set()))
    knots=[x for x in knots if X is None or x<=X]
    if X is None:knots.append(None)
    z=Q(0)
    for l,u in zip(knots,knots[1:]):
        f=int(l>=b)-r*int(l>=c);g=int(l>=B)-s*int(l>=C)
        z+=f*g*(power_inv(l,a)-(power_inv(u,a) if u is not None else 0))/a
    return z

def gram_checks(N):
    pairs=far=0;examples=[]
    for n in range(1,N+1):
        for m in range(n,N+1):
            p,q=rounded(n),rounded(m)
            for a in (Q(1),Q(3,2)):
                k=step_kernel(p,q,a);assert k==gram_closed(p,q,a)==brute_gram(p,q,a)
                if a==1:
                    b,c,r=p;B,C,s=q
                    assert k==r*max(Q(0),Q(1,B)-Q(1,c))
                    if m>=2*n:
                        assert k==0;far+=1
                if q[0]>=p[1]:
                    # rank-one long-distance product without fractional power of r_m
                    assert k==(p[2]-1)*(q[2]*power_inv(q[1],a)-power_inv(q[0],a))/a
                X=ceil_sqrt_point(3*m+1)
                cut=step_kernel(p,q,a,X)
                assert cut==brute_gram(p,q,a,X)
                assert cut==k-(1-p[2])*(1-q[2])*power_inv(X,a)/a
                pairs+=1
            if (n,m) in ((3,4),(5,9),(5,10),(12,25),(17,32)):
                examples.append([n,m,str(step_kernel(p,q)),str(step_kernel(p,q,Q(3,2)))])
    return dict(pairs=pairs,critical_far_zeros=far,examples=examples)

def R(logs,x):
    x=Q(x)
    if x<1:return I(0)
    return sub(ungrid(logs[x.numerator//x.denominator]),I(x))

def source_cells(logs,N):
    """Fully centered source mu on [1,N], rounded thresholds constant on cells."""
    cuts={Q(1),Q(N)}
    for j in range(1,isqrt(2*N)+2):
        for z in (Q(j*j),Q(j*j,2)):
            if 1<z<N:cuts.add(z)
    cuts=sorted(cuts)
    out=[(1,1,rounded(1),I(-1))]
    for l,u in zip(cuts,cuts[1:]):
        mass=sub(R(logs,u),R(logs,l))
        out.append((l,u,rounded(u),mass))
    return out

def evaluate(cells,x):
    raw=I(0);bal=I(0);carry=I(0)
    for _,_,(b,c,r),v in cells:
        raw=add(raw,scale(v,int(x>=b)-2*int(x>=c)))
        bal=add(bal,scale(v,int(x>=b)-r*int(x>=c)))
        carry=add(carry,scale(v,(r-2)*int(x>=c)))
    return raw,bal,carry

def finite_source_receipt(logs,N):
    cells=source_cells(logs,N)
    rawrows=[]
    for j in range(1,isqrt(N)+1):
        x=j*j
        raw,bal,carry=evaluate(cells,x)
        expected=sub(R(logs,x),scale(R(logs,Q(x,2)),2))
        assert AC.intersects(raw,expected) and AC.intersects(raw,add(bal,carry))
        rawrows.append(dict(x=x,raw=grid(raw),balanced=grid(bal),rounding_carry=grid(carry),expected=grid(expected)))
    # Finite source critical Gram evaluated from all signed cells.
    # All later tail belongs to the truncated source, not the actual future.
    gram=I(0)
    for _,_,p,u in cells:
        for _,_,q,v in cells:
            gram=add(gram,scale(mul(u,v),step_kernel(p,q)))
    knots=sorted({b for _,_,(b,c,r),_ in cells}|{c for _,_,(b,c,r),_ in cells})
    direct=I(0)
    for l,u in zip(knots,knots[1:]+[None]):
        _,v,_=evaluate(cells,l)
        direct=add(direct,scale(CO.square(v),Q(1,l)-(Q(1,u) if u else 0)))
    assert AC.intersects(gram,direct)
    # completed Gram has positive tail; keep finite cutoff rank-one exactly.
    X=knots[-1];_,tail,_=evaluate(cells,X)
    cut=I(0)
    for _,_,p,u in cells:
        for _,_,q,v in cells:
            cut=add(cut,scale(mul(u,v),step_kernel(p,q,X=X)))
    carry=scale(CO.square(tail),Q(1,X))
    assert AC.intersects(gram,add(cut,carry))
    return dict(N=N,cells=[[str(l),str(u),b,c,str(r),grid(v)] for l,u,(b,c,r),v in cells],
                square_rows=rawrows,gram=grid(gram),independent=grid(direct),
                cutoff=X,finite_gram=grid(cut),tail_rank_one=grid(carry))

def integrate_linear(A,c,l,u):
    """Squared linear source (A-c*x) on rational cell, x^-2 weight."""
    return add(add(scale(CO.square(A),1/l-1/u),
                   scale(mul(A,sub(log(u),log(l))),-2*c)),I(c*c*(u-l)))

def block_energy(logs,B):
    B=Q(B);Z=2*B
    start=R(logs,B);M=sub(R(logs,Z),start)
    cuts=sorted({B,Z}|{Q(n) for n in range(B.numerator//B.denominator+1,Z.numerator//Z.denominator+1) if B<n<Z})
    direct=I(0);square=I(0)
    for l,u in zip(cuts,cuts[1:]):
        # C_B(x)=psi(floor x)-R(B)-x on this cell.
        A=sub(ungrid(logs[l.numerator//l.denominator]),start)
        direct=add(direct,integrate_linear(A,1,l,u))
        # independent second piece in variable x=2u: M-2C(x/2)=M-2A+x
        direct=add(direct,integrate_linear(sub(M,scale(A,2)),-1,2*l,2*u))
        square=add(square,integrate_linear(sub(A,scale(M,Q(1,3))),1,l,u))
    direct=add(direct,scale(CO.square(M),1/(4*B)))
    rhs=add(scale(square,3),scale(CO.square(M),1/(3*B)))
    assert AC.intersects(direct,rhs)
    assert rhs[1]>=CO.square(M)[0]/(3*B)
    return dict(B=str(B),M=grid(M),direct=grid(direct),complete_square=grid(rhs))

def envelope_receipt(N):
    clocks=[1]*(4*N*N+1)
    marks=CO.labels(4*N*N)
    for n in range(1,len(clocks)):clocks[n]=lcm(clocks[n-1],n)
    rows=[]
    for j in range(2,N+1):
        n=j*j
        H=AC.odd(clocks[2*n-1]);H2=AC.odd(clocks[4*n-1])
        actual=Q(clocks[4*n],clocks[2*n]**2)
        sister=Q(H2,H**2);depth=(4*n).bit_length()-1
        assert actual==sister*Q(2)**(2-depth)
        # Difference at even integer is binary only.
        l=marks[4*n];m=marks[2*n]
        assert l is None and m is None or l and m and l[0]==m[0]==2
        rows.append(dict(j=j,H=str(H),H2=str(H2),ratio=str(sister),
                         binary_exponent=2-depth,full_ratio=str(actual)))
    return rows

def receipt():
    N=256;tab=TP.rows(N);_,_,marks=TP.compile_apertures(tab);logs=CO.prefix_logs(marks)
    # True mark at composite 6 absent; adding fake mark changes actual source cells.
    fake=CO.prefix_logs(marks,fake_at=6)
    a=finite_source_receipt(logs,64);b=finite_source_receipt(fake,64)
    assert a["cells"]!=b["cells"]
    return dict(scale=CO.SCALE,marks=marks,gram=gram_checks(45),centered=a,
                fake_six_gram=b["gram"],local_blocks=[block_energy(logs,B) for B in (3,Q(17,2),16,Q(71,2),64,127)],
                sister_square_envelopes=envelope_receipt(12),
                no_zero_coordinates=True,RH_PROVED=False,coarse_energy_bound_proved=False)

if __name__=="__main__":print(json.dumps(receipt(),sort_keys=True,separators=(",",":")))
