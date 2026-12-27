"""Exact cyclotomic regeneration and seam diagnostics; no global descent claim."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
from math import gcd

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("cyclo_pcp",HERE.parent/"principia_convolutionis_pascalianae/pascal.py")
PC=importlib.util.module_from_spec(sp);sp.loader.exec_module(PC)
PT,RX,R,I,CC,CT,Q=PC.P,PC.RX,PC.R,PC.I,PC.CC,PC.CT,PC.Q
ONE=(1,0,0,0); Z=(0,1,0,0)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(n,a):return tuple(n*x for x in a)
def mul(a,b):
    c=[0]*7
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for k in range(6,3,-1):
        c[k-2]+=c[k];c[k-4]-=c[k]
    return tuple(c[:4])
def power(a,n):
    if type(n) is not int or n<0:raise ValueError("nonnegative exponent")
    ans=ONE
    while n:
        if n%2:ans=mul(ans,a)
        a=mul(a,a);n//=2
    return ans
II=power(Z,3);W=power(Z,4)
ALPHA=add(ONE,II);BETA=add(ONE,scale(-1,W))
U2=scale(-1,II);U3=scale(-1,power(W,2))
def norm(a):
    r=ONE
    for j in (1,5,7,11):
        v=(0,0,0,0)
        for k,c in enumerate(a):v=add(v,scale(c,power(Z,j*k)))
        r=mul(r,v)
    assert r[1:]==(0,0,0)
    return r[0]
def lift(mark,x,y,J=0):
    A,K,C=mark
    p2=mul(power(U2,A),power(ALPHA,2*A))
    p3=mul(power(U3,K),power(BETA,2*K))
    assert p2==scale(2**A,ONE) and p3==scale(3**K,ONE)
    defect=add(scale(y,p2),scale(-x,p3))
    assert defect==scale(C+J,ONE)
    return dict(binary=p2,ternary=p3,carry=scale(C,ONE),current=scale(J,ONE),debt=5*K-3*A)
def val(n,p):
    if type(n) is not int or n<=0 or p<2:raise ValueError("positive valuation argument")
    a=0
    while n%p==0:a+=1;n//=p
    return a
def factor(n):
    a=val(n,2);b=val(n,3);u=n//(2**a*3**b)
    assert gcd(u,6)==1
    return a,b,u
def run(x):
    if type(x) is not int or x<=0 or x%2==0:raise ValueError("positive odd source")
    a,b,u=factor(x+1);Y=3**(a+b)*u-1;e=val(Y,2);y=Y//2**e
    ap,bp,up=factor(y+1);v=a+b;h=val(2**e-1,3)
    assert h==(0 if e%2 else 1+val(e,3))
    t=(2**e-1)//3**h
    chi=val(u+t,3) if v==h else None
    assert bp==(min(v,h) if v!=h else h+chi)
    assert 3**v*u+(2**e-1)==2**(e+ap)*3**bp*up
    bits="1"*a+"0"*e;mark=(a+e,a,3**a-2**a)
    assert PT.mark(bits)==mark
    replay=PC.replay(bits,x);assert replay["terminal"]==y
    return dict(source=x,terminal=y,before=(a,b,u),after=(ap,bp,up),Y=Y,e=e,
                h=h,chi=chi,ternary_unit=t,grade=2*a-3*e,credit=2*ap-3*e,
                mark=mark,bits=bits,replay=replay,lift=lift(mark,x,y))
def sew(sources,terminal=None):
    sources=list(sources)
    if not sources:raise ValueError("nonempty source list")
    runs=[run(x) for x in sources]
    terminal=runs[-1]["terminal"] if terminal is None else terminal
    if type(terminal) is not int or terminal<=0 or terminal%2==0:raise ValueError("positive odd target")
    x0=sources[0];mark=(0,0,0);J=0;terms=[];rows=[];debt=credit=rank_gap=0
    for j,(r,z) in enumerate(zip(runs,sources[1:]+[terminal])):
        A,K,C=mark=PT.star(mark,r["mark"]);k=r["mark"][1]
        delta=z-r["terminal"];terms=[3**k*t for t in terms]+[2**A*delta]
        J=3**k*J+2**A*delta
        assert J==sum(terms)==2**A*z-3**K*x0-C
        seam=tuple(p-q for p,q in zip(factor(z+1),r["after"]))
        debt+=r["grade"];credit+=r["credit"];rank_gap+=seam[0]
        assert debt==5*K-3*A==2*(runs[0]["before"][0]-factor(z+1)[0])+credit+2*rank_gap
        rows.append(dict(index=j+1,run=r,target=z,delta=delta,seam=seam,mark=mark,J=J,
                         L=F(J,3**K),terms=terms[:],bound=sum(abs(t) for t in terms),
                         debt=debt,credit=credit,rank_gap=rank_gap,lift=lift(mark,x0,z,J)))
    faithful=all(r["delta"]==0 for r in rows)
    if faithful:assert PC.replay("".join(r["bits"] for r in runs),x0)["terminal"]==terminal
    assert faithful==all(r["J"]==0 for r in rows)
    return dict(source=x0,terminal=terminal,rows=rows,faithful=faithful)
def gamma_journal(tape,s,q=Q,J=3):
    s,q=F(s),F(q)
    if q==0:raise ValueError("nonzero discount")
    rows=tape["rows"];m=len(rows);chart=I.source_chart(J,m)
    z=[F()]+[q**r["index"]*r["L"] for r in rows]
    f=[F()]+[F(q**r["index"]*2**r["mark"][0]*r["delta"],3**r["mark"][1]) for r in rows]
    assert z==CC.order(1,q,f)
    x=[v for a in z for v in (a,F(),F(),F())]
    native=RX.order_raised(chart,x,s,q)
    A=[native["walsh"][0][0]]
    for g in native["g"]:A.append(A[-1]-15*g)
    raw=[A[j]*chart["denominators"][4*j] for j in range(m+1)]
    assert raw==native["output"][::4]==CC.order(s+1,q,f)
    decoded=CC.order(-s-1,q,raw);assert decoded==f
    delta=[decoded[j]*3**r["mark"][1]/(q**j*2**r["mark"][0]) for j,r in enumerate(rows,1)]
    assert delta==[r["delta"] for r in rows]
    return dict(chart=chart,discount=q,shape=s,signal=z,impulses=f,raw=raw,decoded=delta,
                native=native,anchor=RX.reciprocal_anchor(native["g"]),
                energy=sum(v*v for v in f),prefix_energy=sum(v*v for v in z))
def port(tape,index,e=None):
    row=tape["rows"][index-1];A,K,C=row["mark"];B=row["bound"]
    e=A if e is None else e
    if type(e) is not int or not 0<=e<=A:raise ValueError("binary aperture")
    p=2**e;d=0
    while p*3**d<=2*B:d+=1
    q=3**d;src=RX.source_port(d) if d else None
    r2=(2**A*row["target"]-3**K*tape["source"]-C)%p
    r3=CT.masked_ternary(src["R"],row["J"],q) if d else 0
    pieces=[CT.masked_ternary(src["R"],t,q) if d else 0 for t in row["terms"]]
    assert sum(pieces)%q==r3
    journal=CT.signed_journal(row["terms"],d)
    assert journal["value"]==row["J"] and journal["residue"]==r3
    r=r2+p*((r3-r2)*pow(p,-1,q)%q) if d else r2
    lifted=-B+(r+B)%(p*q)
    assert lifted==row["J"] and abs(lifted)<=B
    return dict(index=index,e=e,d=d,source=src,binary=r2,ternary=r3,terms=pieces,
                moduli=(p,q),bound=B,recovered=lifted,journal=journal)
def finite_credit(edges):
    """Max weight paths including empty paths; None means positive cycle."""
    edges=list(edges);vertices={v for x,y,w in edges for v in (x,y)}
    H={v:0 for v in vertices}
    for _ in range(len(vertices)):
        U=H.copy()
        for x,y,w in edges:U[x]=max(U[x],w+H[y])
        if U==H:return H
        H=U
    if any(H[x]<w+H[y] for x,y,w in edges):return None
    return H
def vacuum_bound(x,n):
    y=x;k=0;path=[x]
    for _ in range(n):
        if y<11:raise ValueError("outside finite core only")
        k+=y%2;y=RX.short_step(y);path.append(y)
    D=5*k-3*n
    lhs=F(y+1,x+1)**5;rhs=F(507,512)**n*F(36,13)**D
    assert lhs<=rhs
    return dict(path=path,debt=D,lhs=lhs,rhs=rhs)

def regeneration_family(ap,bp):
    """Fixed upstream a=1,b=0,e=2, prescribed a'>=1,b'>=2, u'=1."""
    if type(ap) is not int or type(bp) is not int or ap<1 or bp<2:raise ValueError("family domain")
    u=2**(ap+2)*3**(bp-1)-1
    r=run(2*u-1)
    assert r["before"]==(1,0,u) and r["e"]==2 and r["after"]==(ap,bp,1)
    assert r["chi"]==bp-1 and r["credit"]==2*ap-6
    return r

def full_credit_gamma(tape,s,q=Q,J=3):
    """Declared four-lane credit ledger; exact inverse, not scalar observation."""
    rows=tape["rows"];s,q=F(s),F(q);chart=I.source_chart(J,len(rows))
    values=[[F()]*4]+[[F(r["L"]),F(r["run"]["credit"]),F(r["run"]["grade"]),F(r["seam"][0])] for r in rows]
    x=[v for r in values for v in r]
    native=RX.order_raised(chart,x,s,q)
    inv=RX.order_raised(chart,native["output"],-s,q)
    assert inv["output"]==x
    return dict(chart=chart,lanes=("normalized_current","credit","rank_debt","rank_seam"),
                input=x,transport=native,inverse=inv)
