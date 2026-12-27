"""Graded marked powersets, three convolutions and carried Gamma/Oily ports.
Exact arithmetic; declared signals, not selected BBP histories.
"""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("potestas_rx",HERE.parent/"principia_reactivationis_spectralis/reactivation.py")
RX=importlib.util.module_from_spec(sp);sp.loader.exec_module(RX)
R,I,W,CC,CT,B,Q=RX.R,RX.I,RX.W,RX.CC,RX.CT,RX.B,RX.Q
LANES=RX.LANES
BITS=tuple("".join(t) for t in product("01",repeat=4))
ZERO="0000"

def incidence(b):
    if b not in BITS:raise ValueError("four chronological positions")
    return tuple(map(int,b))

def spectral(b):
    w=I.mv(W,incidence(b));assert all(F(x).denominator==1 for x in w)
    return tuple(map(int,w))

def inverse_spectral(w):
    if len(w)!=4:raise ValueError("four coordinates")
    v=tuple(sum(F(W[r][a]*w[r],4) for r in range(4)) for a in range(4))
    if any(a not in (0,1) for a in v):raise ValueError("not a Boolean Walsh point")
    return "".join(str(int(a)) for a in v)

def xor_convolution(w,z):
    if len(w)!=4 or len(z)!=4:raise ValueError("Walsh group")
    return tuple(sum(w[i]*z[i^r] for i in range(4)) for r in range(4))

def boolean_product(a,b):
    x,y=incidence(a),incidence(b);u,v=spectral(a),spectral(b)
    inter=tuple(F(z,4) for z in xor_convolution(u,v))
    union=tuple(i+j-k for i,j,k in zip(u,v,inter))
    xor=tuple(i+j-2*k for i,j,k in zip(u,v,inter))
    bits=lambda vs:"".join(map(str,vs))
    actual=(bits(i*j for i,j in zip(x,y)),bits(i|j for i,j in zip(x,y)),bits(i^j for i,j in zip(x,y)))
    assert tuple(map(inverse_spectral,(inter,union,xor)))==actual
    carry=tuple(i+j for i,j in zip(x,y))
    assert carry==tuple(int(c)+2*int(d) for c,d in zip(actual[2],actual[0]))
    return dict(left=a,right=b,intersection=actual[0],union=actual[1],xor=actual[2],
                intersection_walsh=inter,union_walsh=union,xor_walsh=xor,integer_sum=carry)

def conv(left,right):
    out=Counter()
    for a,x in left.items():
        for b,y in right.items():out[tuple(i+j for i,j in zip(a,b))]+=x*y
    return out

def graded_factor(lanes):
    p=Counter({(0,0,0,0):1})
    for a in lanes:
        w=tuple(W[j][a] for j in range(4))
        p=conv(p,{(0,0,0,0):1,w:1})
    return p

def graded_powerset():
    left,right=graded_factor((0,1)),graded_factor((2,3));p=conv(left,right)
    assert p==Counter(map(spectral,BITS)) and len(p)==16
    ranks=Counter();shells={}
    for b in BITS:
        w=spectral(b);k=w[0];beta=w[1:]
        assert sum(i*i for i in beta)==k*(4-k)
        assert inverse_spectral(w)==b
        assert spectral("".join("1" if c=="0" else "0" for c in b))==(4-k,*(-z for z in beta))
        ranks[k]+=1;shells.setdefault(k,[]).append(beta)
    for k,vs in shells.items():
        assert all(sum(v[j] for v in vs)==0 for j in range(3))
        assert all(F(sum(v[i]*v[j] for v in vs),len(vs))==F(k*(4-k),3)*(i==j)
                   for i in range(3) for j in range(3))
    assert tuple(ranks[k] for k in range(5))==tuple((-1)**k*CC.coefficients(-4,5)[k] for k in range(5))==(1,4,6,4,1)
    return dict(left=left,right=right,polynomial=p,ranks=tuple(ranks[k] for k in range(5)),shells=shells)

# Full chronological affine monoid. first operand happens first.
def star(a,b):
    A,k,C=a;L,h,D=b
    return A+L,k+h,3**h*C+2**A*D

def mark(bits):
    m=RX.parity_mark(bits)
    return m["A"],m["k"],m["C"]

def monoid_conv(left,right):
    out=Counter()
    for a,x in left.items():
        for b,y in right.items():out[star(a,b)]+=x*y
    return out

def chronological_power(n):
    if type(n) is not int or n<0:raise ValueError("finite length")
    p=Counter({(0,0,0):1});atom={(1,0,0):1,(1,1,1):1}
    for _ in range(n):p=monoid_conv(p,atom)
    return p

def carry_range(A,k):
    if not (type(A) is int and type(k) is int and 0<=k<=A):raise ValueError("rank/clock")
    low=3**k-2**k
    return low,2**(A-k)*low

def carry_depth(A,k):
    low,high=carry_range(A,k);d=1
    while 3**d<=high-low:d+=1
    return d

def recover_carry(A,k,residue,d):
    low,high=carry_range(A,k);m=3**d
    if d<1 or m<=high-low:raise ValueError("aperture too small")
    C=low+(residue-low)%m
    if C>high:raise ValueError("outside carry interval")
    return C

def recover_word(A,k,C):
    low,high=carry_range(A,k)
    if type(C) is not int or not low<=C<=high:raise ValueError("carry interval")
    M=2**A;residue=(-C*pow(3**k,-1,M))%M if A else 0
    x=residue or M;path=[x];bits=""
    for _ in range(A):
        bits+=str(x%2);x=RX.short_step(x);path.append(x)
    if mark(bits)!=(A,k,C):raise ValueError("mark not realized")
    return dict(bits=bits,residue=residue,representative_path=path)

def chronology(blocks,terminal=None,source=None):
    blocks=tuple(blocks);bits="".join(blocks)
    for b in blocks:incidence(b)
    A,k,C=mark(bits);total=(0,0,0);tape=[]
    for j,b in enumerate(blocks):
        old=total;total=star(total,mark(b))
        tape.append(dict(age=j,word=b,rank=spectral(b)[0],walsh=spectral(b),old=old,mark=mark(b),total=total))
    assert total==(A,k,C)
    word=recover_word(A,k,C);assert word["bits"]==bits
    lat=RX.parity_lattice(bits);r=lat["x"];M=2**A
    if source is not None:
        if type(source) is not int or source<=0 or source%M!=r:raise ValueError("source cylinder")
        y=(3**k*source+C)//M
        if terminal is not None and terminal!=y:raise ValueError("terminal disagreement")
        terminal=y
    elif terminal is not None:
        if type(terminal) is not int or terminal<=0:raise ValueError("positive endpoint")
        x=F(M*terminal-C,3**k)
        if x.denominator!=1 or x<=0:raise ValueError("source not realized")
        source=int(x)
    else:
        source=r or M;terminal=(3**k*source+C)//M
    y=source;path=[y]
    for i,b in enumerate(bits):
        assert int(b)==y%2;y=RX.short_step(y);path.append(y)
    assert y==terminal
    h=(source-r)//M;assert terminal==lat["y"]+3**k*h
    positions=[j for j,b in enumerate(bits) if b=="1"]
    terms=tuple(2**j*3**(k-1-i) for i,j in enumerate(positions))
    assert sum(terms)==C
    journal=CT.signed_journal(terms,carry_depth(A,k));assert journal["value"]==C
    # Keep leading even segment, all odd starts, trailing open segment; do not
    # infer trailing valuation until endpoint is odd or more bits are observed.
    accelerated=None
    if bits and bits[0]=="1" and terminal%2:
        accelerated=RX.accelerated(bits);assert CC.mark(accelerated)[:3]==(k,A,C)
    return dict(blocks=blocks,bits=bits,A=A,k=k,C=C,source=source,terminal=terminal,
                quotient=h,lattice=lat,path=path,endpoint_parity=terminal%2,
                positions=positions,terms=terms,journal=journal,accelerated=accelerated,tape=tape)

def ratio(j,J,a):
    D=8*(J+j);return F(D+a-8,D+a)

def response(j,J,b):
    return sum((ratio(j,J,a)*v for a,v in zip(LANES,incidence(b))),F())

def responses(j,J):
    if j<1 or J<0:raise ValueError("source age")
    values={b:response(j,J,b) for b in BITS}
    assert len(set(values.values()))==16
    return values

def encode(chart,blocks):
    if len(blocks)!=chart["t"]:raise ValueError("terminal cell")
    return [F(d)*v for d,v in zip(chart["denominators"],[i for b in blocks for i in incidence(b)]+[0]*4)]

def decode_gamma(chart,g,origin,s,q=Q,ranks=None):
    """Exact all-subset decode. Known rank tape allows any nonzero sq.
    Otherwise separate integer and signed subunit fractional response.
    """
    s,q=F(s),F(q);t=chart["t"];J=chart["J"]
    if not s*q or len(g)!=t or origin not in range(5):raise ValueError("origin/order")
    if ranks is None and 4*abs(s*q)>1:raise ValueError("need carried rank tape outside subunit aperture")
    if ranks is not None and (len(ranks)!=t+1 or ranks[0]!=origin or ranks[-1]!=0 or any(k not in range(5) for k in ranks)):
        raise ValueError("rank tape")
    A=[F(origin)];coeff=CC.coefficients(s,t+1);out=[];tape=[];previous_rank=int(origin)
    for g0 in g:A.append(A[-1]-15*g0)
    for j in range(1,t+1):
        known=sum((coeff[j-l]*q**(j-l)*sum((F(8*(J+l)+a,8*(J+j)+a)*v for a,v in zip(LANES,incidence(b))),F())
                   for l,b in enumerate(out)),F())
        rem=A[j]-known
        if ranks is None:
            rank=rem.numerator//rem.denominator if s*q>0 else -((-rem.numerator)//rem.denominator)
        else:rank=ranks[j]
        if rank not in range(5) or (j==t and rank!=0):raise ValueError("rank or terminal mismatch")
        values=responses(j,J)
        matches=[b for b,x in values.items() if sum(incidence(b))==previous_rank and s*q*x==rem-rank]
        if len(matches)!=1:raise ValueError("non-code or lost carry")
        b=matches[0];out.append(b)
        tape.append(dict(j=j,aggregate=A[j],older=known,residual=rem,rank=rank,previous_rank=previous_rank,
                         subset=b,values=values,walsh=spectral(b)))
        previous_rank=rank
    return dict(blocks=tuple(out),aggregate=A,tape=tape)

def noise_gap(J,j,s,q=Q):
    """Global conservative gap between (integer rank, subset) response pairs."""
    v=sorted(responses(j,J).values());sq=abs(F(s)*F(q))
    if not sq or 4*sq>1:raise ValueError("subunit scope")
    return min(sq*min(b-a for a,b in zip(v,v[1:])),1-sq*v[-1])

def gamma_probe(J,blocks,s,q=Q,rank_tape=False):
    chart=I.source_chart(J,len(blocks));x=encode(chart,blocks)
    out=RX.order_raised(chart,x,s,q);ranks=[sum(incidence(b)) for b in blocks]+[0]
    d=decode_gamma(chart,out["g"],out["walsh"][0][0],s,q,ranks if rank_tape else None)
    assert d["blocks"]==tuple(blocks)
    assert R.raw_gamma(chart,out["output"],-F(s),q)["output"]==x
    return dict(chart=chart,coefficients=x,transport=out,decode=d,chronology=chronology(d["blocks"]),
                anchor=RX.reciprocal_anchor(out["g"]))

def point_product(chart,x,y):
    return [F(u*v,d) for u,v,d in zip(x,y,chart["denominators"])]

def transport_product(chart,x,y,s,q=Q):
    """Arguments already Gamma-transformed raw coefficients; transport Boolean
    intersection by conjugation, not a naive pointwise product after mixing."""
    u=R.raw_gamma(chart,x,-F(s),q)["output"];v=R.raw_gamma(chart,y,-F(s),q)["output"]
    return R.raw_gamma(chart,point_product(chart,u,v),s,q)["output"]

def multi_age_grade(chart,x,s,q=Q):
    """All squarefree lane products at each target, with full tuple of ages."""
    J=chart["J"];t=chart["t"];coeff=CC.coefficients(s,t+1);d=chart["denominators"]
    raw=R.raw_gamma(chart,x,s,q)["output"];out=[]
    for j in range(t+1):
        lane_terms=[[coeff[j-l]*F(q)**(j-l)*F(x[4*l+a],d[4*j+a]) for l in range(j+1)] for a in range(4)]
        row={}
        for b in BITS:
            A=[a for a,v in enumerate(b) if v=="1"]
            terms=[]
            for ages in product(range(j+1),repeat=len(A)):
                val=F(1)
                for a,l in zip(A,ages):val*=lane_terms[a][l]
                terms.append((ages,val))
            total=sum((v for _,v in terms),F());expected=F(1)
            for a in A:expected*=F(raw[4*j+a],d[4*j+a])
            assert total==expected
            row[b]=dict(total=total,terms=terms,common=sum((v for ages,v in terms if len(set(ages))<=1),F()))
        out.append(row)
    return out

def talisman_port(blocks,terminal=None,source=None):
    c=chronology(blocks,terminal,source);A,k,C=(c[n] for n in ("A","k","C"))
    depth=carry_depth(A,k);src=RX.source_port(depth)
    r=CT.masked_ternary(src["R"],C,3**depth)
    recovered=recover_carry(A,k,r,depth);assert recovered==C
    word=recover_word(A,k,recovered);assert word["bits"]==c["bits"]
    return dict(chronology=c,source_port=src,mask=C,depth=depth,residue=r,recovered=recovered,word=word)


def coupled_probe(J,blocks,s,q=Q,rank_tape=False):
    """Gamma decoder -> chronological affine carry -> same-source masked
    Talisman aperture -> binary replay, keeping every intervening tape."""
    g=gamma_probe(J,blocks,s,q,rank_tape)
    c=g["chronology"];t=talisman_port(g["decode"]["blocks"],terminal=c["terminal"])
    assert t["word"]["bits"]==c["bits"] and t["chronology"]["source"]==c["source"]
    return dict(gamma=g,talisman=t)
