"""Exact Walsh parity blocks, ternary suffix decoding, carried Gamma response.

The Walsh language is restricted, the BBP lane signal a declared encoding,
and the Talisman masked character a comparison, not an unmodified source
observation. All arithmetic exact; no Collatz termination claim.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from itertools import product
import importlib.util

HERE=Path(__file__).resolve().parent
def load(name,path):
    sp=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
R=load("react_rs",HERE.parent/"principia_rigiditatis_spectralis/rigidity.py")
SK=load("react_skeleton",HERE/"donors/principia_sceleti_arithmetici/skeleton.py")
CT=SK.CT;CC=CT.CC;I=R.I;W=R.W;B,Q=R.B,R.Q
WORDS=tuple("".join("1" if W[j][i]==1 else "0" for j in range(4)) for i in range(4))
assert WORDS==("1111","1100","1010","1001")
LANES=(1,4,5,6)

def short_step(x):
    if type(x) is not int or x<=0:raise ValueError("positive integer")
    return (3*x+1)//2 if x%2 else x//2

def parity_mark(bits):
    if any(b not in "01" for b in bits):raise ValueError("binary time word")
    C=k=0;tape=[]
    for j,b in enumerate(bits):
        old=C
        if b=="1":C=3*C+2**j;k+=1
        tape.append(dict(j=j,bit=int(b),old=old,C=C,rank=k))
    return dict(bits=bits,k=k,A=len(bits),C=C,tape=tape)

def parity_lattice(bits,odd_end=False):
    m=parity_mark(bits);A,k,C=m["A"],m["k"],m["C"];base=2**A
    x=(-C*pow(3**k,-1,base))%base if A else 0
    y=(3**k*x+C)//base
    if odd_end and y%2==0:x+=base;y+=3**k
    return dict(mark=m,x=x,y=y,dx=base*(2 if odd_end else 1),
                dy=3**k*(2 if odd_end else 1),odd_end=odd_end)

def accelerated(bits):
    if not bits or bits[0]!="1":raise ValueError("odd-start and odd-end sewing required")
    positions=[j for j,b in enumerate(bits) if b=="1"]+[len(bits)]
    w=tuple(b-a for a,b in zip(positions,positions[1:]))
    k,A,C,*_=CC.mark(w);m=parity_mark(bits)
    assert (k,A,C)==(m["k"],m["A"],m["C"])
    return w

@lru_cache(None)
def block(label):
    if label not in WORDS:raise ValueError("outside Walsh language")
    w=accelerated(label);k,A,C,*_=CC.mark(w)
    x,dx,y,dy=CC.lattice(w)
    p=parity_lattice(label,True)
    assert (x,dx,y,dy)==(p["x"],p["dx"],p["y"],p["dy"])
    assert CC.itinerary(x,k)[0]==w
    return dict(label=label,lane=LANES[WORDS.index(label)],word=w,k=k,A=A,C=C,
                residue=y%3**k,x=x,dx=dx,y=y,dy=dy,parity=p)

def mark_blocks(labels):
    labels=tuple(labels);w=tuple(a for b in labels for a in block(b)["word"])
    K,A,C,P,history=CC.mark(w)
    acc=0;rank=0;tape=[]
    for j,b in enumerate(labels):
        m=block(b);old=acc
        acc=3**m["k"]*acc+16**j*m["C"];rank+=m["k"]
        tape.append(dict(index=j,label=b,old=old,C=acc,K=rank,A=4*(j+1)))
    assert (rank,4*len(labels),acc)==(K,A,C)
    x,dx,y,dy=CC.lattice(w)
    return dict(labels=labels,word=w,K=K,A=A,C=C,powers=P,history=history,
                x=x,dx=dx,y=y,dy=dy,residue=y%3**K,tape=tape)

def decode_ternary(K,r):
    """Restricted language inverse with total odd-step count (ternary depth).

    Interior endpoints are ternary units. I and D overlap mod 9, but a
    putative D predecessor is divisible by 3 when output is -1 mod 27.
    """
    if type(K) is not int or K<0 or K%2:raise ValueError("nonnegative even rank")
    original=(K,r%3**K);y=original[1];rev=[];tape=[]
    while K:
        u=y%9
        if u==2:b="1100"
        elif u==1:b="1010"
        elif u==8:
            if K==2 or y%27!=26:b="1001"
            elif y%81==80:b="1111"
            else:raise ValueError("forbidden intermediate depth-three terminal")
        else:raise ValueError("outside Walsh suffix port")
        m=block(b);k=m["k"]
        if k>K or y%3**k!=m["residue"]:raise ValueError("incompatible rank/port")
        n=(16*y-m["C"])//3**k;assert (16*y-m["C"])%3**k==0
        K1=K-k;z=n%3**K1
        if K1 and z%3==0:raise ValueError("nonunit interior Collatz predecessor")
        tape.append(dict(rank=K,residue=y,label=b,quotient=n,next_rank=K1,next_residue=z))
        rev.append(b);K,y=K1,z
    labels=tuple(reversed(rev));out=mark_blocks(labels)
    assert (out["K"],out["residue"])==original
    return dict(labels=labels,mark=out,tape=tape)

def decode_terminal(K,y):
    if type(y) is not int or y<=0 or y%2==0:raise ValueError("positive odd terminal")
    r=decode_ternary(K,y);m=r["mark"];x=F(2**m["A"]*y-m["C"],3**K)
    if x.denominator!=1 or x<=0 or x%2!=1:raise ValueError("invalid positive source")
    x=int(x)
    if (x-m["x"])%m["dx"]:raise ValueError("source cylinder")
    w,path=CC.itinerary(x,K)
    assert w==m["word"] and path[-1]==y
    quotient=(y-m["y"])//m["dy"]
    assert y==m["y"]+m["dy"]*quotient and x==m["x"]+m["dx"]*quotient
    return dict(source=x,terminal=y,quotient=quotient,orbit=path,decode=r)

def skeleton_tape(labels,x):
    """Same actual odd itinerary, independently checked on SK sibling rails."""
    m=mark_blocks(labels)
    if x<=0 or x%2==0 or x%m["dx"]!=m["x"]:raise ValueError("outside legal cylinder")
    w,path=CC.itinerary(x,m["K"]);assert w==m["word"]
    out=[];j=0
    for b in labels:
        steps=[]
        for a in block(b)["word"]:
            before,after=path[j:j+2];root,a0=SK.I(after);h=(a-a0)//2
            assert a==a0+2*h and h>=0 and SK.S(root,h)==before
            steps.append(dict(before=before,after=after,depth=a,root=root,minimal=a0,height=h));j+=1
        out.append(dict(label=b,steps=steps))
    return out

def unit_images():
    """Disjoint interior branch images mod 243, not all ternary units."""
    modulus=243;out={}
    for b in WORDS:
        m=block(b);k=m["k"];q=3**(k+1)
        roots={((3**k*x+m["C"])*pow(16,-1,q))%q for x in (1,2)}
        out[b]=sorted(r for r in range(modulus) if r%q in roots)
    assert len(set().union(*map(set,out.values())))==sum(map(len,out.values()))==56
    return out

def general_flags(word):
    """Two extra flags extend sign-word labels to all 16 binary time blocks."""
    if len(word)!=4 or any(b not in "01" for b in word):raise ValueError("four bits")
    w=list(word);first=int(w[0]=="0");w[0]="1"
    last=sum(map(int,w))%2
    if last:w[-1]=str(1-int(w[-1]))
    label="".join(w);assert label in WORDS
    return label,first,last

def unflags(label,first,last):
    if label not in WORDS or first not in (0,1) or last not in (0,1):raise ValueError("flags")
    w=list(label)
    if last:w[-1]=str(1-int(w[-1]))
    if first:w[0]="0"
    return "".join(w)

def actual_blocks(seed,count):
    if type(seed) is not int or seed<=0 or count<0:raise ValueError("scope")
    x=seed;out=[]
    for j in range(count):
        path=[x];bits=[]
        for _ in range(4):
            bits.append(str(x%2));x=short_step(x);path.append(x)
        word="".join(bits);label,first,last=general_flags(word);m=parity_mark(word)
        assert unflags(label,first,last)==word
        assert 16*x==3**m["k"]*path[0]+m["C"]
        odd_sewn=path[0]%2==path[-1]%2==1
        row=dict(j=j,path=path,word=word,label=label,first=first,last=last,
                 odd_sewn=odd_sewn,hit=odd_sewn and word in WORDS,mark=m)
        if odd_sewn:
            w=accelerated(word);a,ys=CC.itinerary(path[0],len(w));assert a==w and ys[-1]==x
            row["accelerated"]=w
        out.append(row)
    return out

def kappa(chart):
    d=chart["denominators"];n=chart["t"]+1
    return [[[sum(F(W[u][a]*W[v][a],4*d[4*j+a]) for a in range(4))
              for v in range(4)] for u in range(4)] for j in range(n)]

def order_raised(chart,x,s,q=Q):
    """Exact raw Gamma = ordinary Walsh Gamma - 8s q K S Gamma_(s+1).

    CCa's native order is independently used on real marked Walsh history.
    """
    initial=R.split(chart,x);w=initial["walsh"];n=len(w);s=F(s);q=F(q)
    U=I.tr([CC.order(s,q,c) for c in I.tr(w)])
    E=I.tr([CC.order(s+1,q,c) for c in I.tr(w)])
    K=kappa(chart);mixed=[R.zeros(4)]+[[-8*s*q*v for v in I.mv(K[j],E[j-1])] for j in range(1,n)]
    out=[[a+b for a,b in zip(r,z)] for r,z in zip(U,mixed)]
    A=[r[0] for r in out];g=[(a-b)/(B-1) for a,b in zip(A,A[1:])]
    result=R.join(chart,g,A[0],[r[1:] for r in out])
    oracle=R.raw_gamma(chart,x,s,q)
    assert result==oracle["output"] and g==oracle["g"] and out==oracle["walsh"]
    gamma_g=CC.order(s,q,initial["g"])
    coeff=CC.coefficients(s,n)
    boundary=[-initial["origin"]*coeff[j+1]*q**(j+1)/(B-1) for j in range(n-1)]
    leakage=[(a[0]-b[0])/(B-1) for a,b in zip(mixed,mixed[1:])]
    assert g==[a+b+c for a,b,c in zip(gamma_g,boundary,leakage)]
    return dict(initial=initial,ordinary=U,order_raised=E,kappa=K,mixing=mixed,walsh=out,g=g,
                gamma_g=gamma_g,boundary=boundary,leakage=leakage,output=result,native_tape=oracle["tape"])

def contrast_force_bound(J,s,q=Q):
    """Uniform width bound, integer order for exact rational evaluation."""
    if J<0 or type(s) is not int or not 0<q<1:raise ValueError("scope")
    return F(32*abs(s),15*(8*J+1)**2)*q/(1-q)**(abs(s)+1)

def reciprocal_anchor(g):
    """Same force, forward zero origin vs terminal-zero reciprocal anchor."""
    n=len(g);forward=[F()]
    for v in g:forward.append(B*forward[-1]-v)
    reverse=[F()]
    for v in reversed(g):reverse.append(Q*(reverse[-1]+v))
    reverse=list(reversed(reverse));anchor=reverse[0]
    assert all(a==b-B**j*anchor for j,(a,b) in enumerate(zip(forward,reverse)))
    return dict(forward=forward,reverse=reverse,anchor=anchor,terminal=forward[-1])

def hidden_impulse(J,t,s):
    a=I.source_chart(J,t);local=[[F(1),F(),F()]]+[R.zeros(3) for _ in range(t)]
    x=R.join(a,R.zeros(t),0,local);g=order_raised(a,x,s)
    assert all(v==0 for v in g["initial"]["g"]) and any(g["g"])
    if type(s) is int:
        assert R.norm2(g["g"])<=contrast_force_bound(J,s)**2
    v=reciprocal_anchor(g["g"]);A=[w[0] for w in g["walsh"]]
    if s>0:
        assert A[0]==0 and all(z<0 for z in A[1:])
        assert all(abs(v["forward"][j])>=B**(j-2)*abs(A[1]) for j in range(2,t+1))
    return dict(chart=a,transport=g,anchor=v)

def encode_signal(chart,labels):
    """Declared one-hot Oily label at each actual denominator age, last zero."""
    if len(labels)!=chart["t"] or any(b not in WORDS for b in labels):raise ValueError("marked symbol shape")
    d=chart["denominators"];x=R.zeros(len(d))
    for j,b in enumerate(labels):
        k=WORDS.index(b);x[4*j+k]=F(d[4*j+k])
    return x

def decode_signal(chart,g,origin,s,q=Q):
    """Exact delayed decoder from scalar visible force plus carried origin.
    Unit one-hot, known aperture, known order, extra terminal zero.
    """
    t=chart["t"];d=chart["denominators"];s=F(s);q=F(q)
    if s==0 or q==0 or len(g)!=t or origin!=1:raise ValueError("missing separation/anchor")
    A=[F(origin)]
    for v in g:A.append(A[-1]-(B-1)*v)
    coeff=CC.coefficients(s,t+1);found=[];tape=[]
    for j in range(1,t+1):
        known=sum((coeff[j-l]*q**(j-l)*F(d[4*l+k],d[4*j+k])
                   for l,k in enumerate(found)),F())
        residual=A[j]-F(j<t)-known
        options=[s*q*F(d[4*(j-1)+k],d[4*j+k]) for k in range(4)]
        matches=[k for k,v in enumerate(options) if v==residual]
        if len(matches)!=1:raise ValueError("non-code residual or lost carry")
        k=matches[0];gap=min(abs(a-b) for i,a in enumerate(options) for b in options[i+1:])
        found.append(k);tape.append(dict(time=j,aggregate=A[j],known=known,residual=residual,
                                        candidates=options,choice=k,lane=LANES[k],gap=gap))
    return dict(labels=tuple(WORDS[k] for k in found),aggregate=A,tape=tape)

def signal_probe(J,labels,s,q=Q):
    a=I.source_chart(J,len(labels));x=encode_signal(a,labels)
    out=order_raised(a,x,s,q);origin=out["walsh"][0][0]
    decoded=decode_signal(a,out["g"],origin,s,q)
    assert decoded["labels"]==tuple(labels)
    assert R.raw_gamma(a,out["output"],-s,q)["output"]==x
    return dict(chart=a,labels=tuple(labels),coefficients=x,transport=out,decoder=decoded,
                native_carry=mark_blocks(labels))

@lru_cache(None)
def source_port(K):
    if K<1:raise ValueError("positive mark depth")
    n=CT.birth_bound(K)
    _,raw,D,M,lanes=list(CC.talisman_rows(n))[-1]
    assert D%3**K==0 and raw==15*I.E.DUCK.lifted_orbit(n)
    return dict(clock=n,R=raw,D=D,M=M,lanes=lanes,depth=K)

def port_decode(labels):
    m=mark_blocks(labels);K=m["K"]
    source=source_port(K);r=CT.masked_ternary(source["R"],m["C"],3**K)
    assert r==m["C"]%3**K
    endpoint=(pow(2,-m["A"],3**K)*r)%3**K
    dec=decode_ternary(K,endpoint)
    assert dec["labels"]==tuple(labels)
    journal=CT.signed_journal(CT.native_terms(m["word"]),K)
    assert journal["value"]==m["C"] and journal["residue"]==r
    return dict(source=source,mask=m["C"],carry_residue=r,endpoint_residue=endpoint,
                decode=dec,signed_ternary_journal=journal)
