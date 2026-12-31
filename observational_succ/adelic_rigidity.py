"""RA: primitive cofactor transport of exact Hurwitz pulses.

Fixed-source chronology is mandatory. Prime-to-six valuation variation
is not independent information, and finite prime support is a conditional
rigidity hypothesis, not an established property of arbitrary orbits.
"""
from fractions import Fraction as Q
from math import gcd, factorial, prod
from observational_succ.spectral_conservation import (
    conservation_tape, decode_pulse, moment_pulse, occupation_cap, valuation,
)
from observational_succ.cucc import actual_step
from observational_succ.talisman_existential import convolution
from observational_succ.ascensio_observers import gamma
from observational_succ.talisman_riemann_zappa import first_split, shell_weight


def cofactor(x):
    actual_step(x)
    return 6*x+1


def word_cofactor(x,word):
    """Actual lawful finite window. B is the positive primitive Gamma offset."""
    m=cofactor(x);current=x;K=C=B=0
    word=tuple(word)
    if not word:raise ValueError("nonempty window")
    impulses=[];rows=[]
    for i,a in enumerate(word):
        b,y=actual_step(current)
        if type(a) is not int or a!=b:raise ValueError("wrong branch")
        rail,raw=convolution(((K,1),),((a,1),(0,3)))
        impulse=sum(w*2**int(n) for n,w in rail)
        assert impulse==2**K*(2**a+3)
        impulse=int(impulse)
        impulses.append(impulse)
        C=3*C+2**K;B=3*B+impulse;K+=a
        assert B==6*C+2**K-3**(i+1)
        assert 2**K*cofactor(y)==3**(i+1)*m+B
        rows.append(dict(clock=i,a=a,x=current,y=y,K=K,C=C,B=B,
                         rail=rail,journal=raw,impulse=impulse))
        current=y
    G=gamma(impulses,1,3);assert gamma(G,-1,3)==tuple(impulses)
    assert G[-1]==B
    n=len(word);z=cofactor(current);g=gcd(m,z)
    assert gcd(B,6)==1 and B>0 and B*2**n<=6*2**K*3**n
    assert g==gcd(m,B) and 6*3**K>=g
    return dict(source=x,terminal=current,word=word,K=K,C=C,B=B,
                cofactors=(m,z),gcd=g,rows=rows,gamma=G,impulses=impulses,
                exact_bound=Q(6*2**K*3**n,2**n),coarse_bound=6*3**K)


def cofactor_shells(x,y,depth):
    """Paid odd states, compare coefficient residues and underlying sources."""
    m,n=cofactor(x),cofactor(y)
    if type(depth) is not int or depth<1:raise ValueError("positive aperture")
    M=2**depth
    c=first_split(x%M,y%M,depth)
    d=first_split(m%(2*M),n%(2*M),depth+1)
    assert d==c+1
    Z=tuple(shell_weight(c,j,depth) for j in range(1,depth+1))
    W=tuple(shell_weight(d,j+1,depth+1) for j in range(1,depth+1))
    assert W==tuple(2*z for z in Z)
    g=gcd(m,n);left,right=m//g,n//g;H=left*right
    h=None
    if x!=y:
        u,v=valuation(x-y,2),valuation(x-y,3)
        assert valuation(m-n,2)==u+1 and valuation(m-n,3)==v+1
        h=2**(u+1)*3**(v+1)
        assert (left-right)%h==0
        assert max(left,right)>=h+1 and H>=h+1
    return dict(sources=(x,y),cofactors=(m,n),gcd=g,reduced=(left,right),
                height_product=H,height_max=max(left,right),
                difference=m-n,rank_lower=None if h is None else h+1,
                cuts=(c,d),source_shells=Z,cofactor_shells=W,
                variation=(tuple(map(abs,Z)),tuple(map(abs,W))),merged=x==y)


def factor(n):
    """Exact finite audit only, trial division; no factorization hidden in proofs."""
    if type(n) is not int or n<1:raise ValueError("positive integer")
    value=n;rows=[]
    p=2
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if e:rows.append((p,e))
        p=3 if p==2 else p+2
    if n>1:rows.append((n,1))
    assert prod(p**e for p,e in rows)==value
    return tuple(rows)


def min_spacing(q,r=1):
    """Necessary integral binary-clock gap if (6*3^gap)^r >= q."""
    if type(q) is not int or type(r) is not int or q<1 or r<1:
        raise ValueError("positive threshold and deck size")
    gap=1;c=18
    while c**r<q:
        c*=3;gap+=1
    return gap


def _clock(xs,letters):
    if len(xs)!=len(letters)+1 or not xs:raise ValueError("aligned source tape")
    K=[0]
    for x,y,a in zip(xs,xs[1:],letters):
        if actual_step(x)!=(a,y):raise ValueError("nonlawful tape")
        K.append(K[-1]+a)
    assert 2**K[-1]*xs[-1]<=4**len(letters)*xs[0]
    return tuple(K)


def recurrence_spacing(xs,letters,divisor):
    """Any coprime-to-six divisor, not just a prime power."""
    xs,letters=tuple(xs),tuple(letters);K=_clock(xs,letters)
    if type(divisor) is not int or divisor<=1 or gcd(divisor,6)!=1:
        raise ValueError("primitive conductor")
    indices=tuple(i for i,x in enumerate(xs) if cofactor(x)%divisor==0)
    s=min_spacing(divisor);records=[]
    for l,r in zip(indices,indices[1:]):
        W=word_cofactor(xs[l],letters[l:r]);gap=K[r]-K[l]
        assert W["B"]%divisor==0 and gap>=s
        records.append(dict(indices=(l,r),gap=gap,window=W))
    upper=1+K[-1]//s
    assert len(indices)<=upper
    return dict(divisor=divisor,indices=indices,spacing=s,gaps=records,
                upper=upper,K=K)


def finite_deck(xs,letters,primes,bits):
    """Marks whose part on a fixed finite deck is >= 2^bits.
    Exact marked dominant-prime spacing, with no full factorization.
    """
    xs,letters,primes=tuple(xs),tuple(letters),tuple(primes)
    if (not primes or len(set(primes))!=len(primes)
        or any(type(p) is not int or p<5 or factor(p)!=((p,1),) for p in primes)
        or type(bits) is not int or bits<0):
        raise ValueError("nonempty distinct primitive-prime deck and threshold")
    K=_clock(xs,letters);r=len(primes);s=min_spacing(2**bits,r);rows=[];groups={p:[] for p in primes}
    for i,x in enumerate(xs):
        m=cofactor(x);parts=[]
        for p in primes:
            n,e=m,0
            while n%p==0:n//=p;e+=1
            parts.append((p,e,p**e))
        part=prod(z for p,e,z in parts)
        if part>=2**bits:
            p,e,dominant=max(parts,key=lambda t:(t[2],t[0]))
            assert dominant**r>=2**bits
            groups[p].append((i,dominant))
        else:p=None
        rows.append(dict(clock=i,m=m,parts=parts,part=part,dominant=p))
    witnesses=[]
    for p,marks in groups.items():
        for (l,z),(j,w) in zip(marks,marks[1:]):
            gap=K[j]-K[l];g=gcd(cofactor(xs[l]),cofactor(xs[j]))
            assert g%min(z,w)==0 and min(z,w)**r>=2**bits
            W=word_cofactor(xs[l],letters[l:j])
            assert gap>=s and W["gcd"]==g
            witnesses.append(dict(prime=p,occurrences=(l,j),dominant=(z,w),window=W,gap=gap))
    high=sum(map(len,groups.values()));upper=min(len(xs),r*(1+K[-1]//s))
    assert high<=upper
    return dict(primes=primes,bits=bits,spacing=s,rows=rows,groups=groups,
                witnesses=witnesses,high=high,upper=upper,K=K)


def support_floor(xs,letters):
    """Factorization-free lower bound on distinct primitive primes.
    Threshold census is on actual states; each rejected deck size is certified.
    """
    xs,letters=tuple(xs),tuple(letters);K=_clock(xs,letters)
    if len(set(xs))!=len(xs):return dict(status="outside distinct-state domain")
    m=tuple(map(cofactor,xs));bits=tuple(range(1,max(m).bit_length()))
    counts=tuple((b,sum(z>=2**b for z in m)) for b in bits)
    rejected=[];r=1
    while True:
        violations=tuple((b,h,min_spacing(2**b,r),r*(1+K[-1]//min_spacing(2**b,r)))
                         for b,h in counts if h>r*(1+K[-1]//min_spacing(2**b,r)))
        if not violations:break
        rejected.append(dict(size=r,violations=violations));r+=1
    return dict(status="certified",lower=r,rejected=rejected,threshold_counts=counts,K=K)


def adelic_tape(source,turns,*,audit_factors=False):
    """Full native parent pulse, Gamma and bipolar carry plus primitive ledger."""
    P=conservation_tape(source,turns);T=P["native"];xs=T["states"];letters=T["letters"]
    K=_clock(xs,letters);m=tuple(map(cofactor,xs))
    # Recover actual primitive coefficient directly from the paid square impulses.
    for row,n in zip(P["rows"],m):
        square=next(p for p in row["pulses"] if p["degree"]==2)
        assert decode_pulse(square["value"])["coefficient"]==n
    end=moment_pulse(xs[-1],turns,K[-1])
    assert decode_pulse(end["value"])["coefficient"]==m[-1]
    nodes=[];whole=Q(1);primitive=Q(1);H=1
    fac=tuple(factor(n) for n in m) if audit_factors else None
    vector={}
    for i,(a,x,y) in enumerate(zip(letters,xs,xs[1:])):
        Z=cofactor_shells(x,y,8);left,right=Z["reduced"];g=Z["gcd"]
        assert g==gcd(m[i],2**a+3)
        assert 2**a*m[i+1]==3*m[i]+2**a+3
        R=Q(2**a*m[i+1],3*m[i]);P6=Q(right,left)
        assert R>1 and R==1+Q(2**a+3,3*m[i])
        assert (valuation(R,2),valuation(R,3))==(a,-1)
        whole*=R;primitive*=P6;H*=Z["height_product"]
        signed=None
        if fac is not None:
            f,h=map(dict,fac[i:i+2])
            signed=tuple((p,h.get(p,0)-f.get(p,0)) for p in sorted(f.keys()|h.keys()))
            val=prod(Q(p)**e for p,e in signed)
            assert val==P6 and prod(p**abs(e) for p,e in signed)==Z["height_product"]
            for p,e in signed:vector[p]=vector.get(p,0)+e
        nodes.append(dict(clock=i,source=x,terminal=y,letter=a,K=K[i],cofactors=m[i:i+2],
                          gcd=g,correction=R,primitive=P6,height=Z["height_product"],
                          signed_prime_delta=signed,shells=Z))
    assert whole==Q(2**K[-1]*m[-1],3**turns*m[0])
    assert primitive==Q(m[-1],m[0])
    if fac is not None:assert prod(Q(p)**e for p,e in vector.items())==primitive
    # Compulsory primitive turnover paid at each actual nonmerging switch.
    switch=[];turnover=1;rank_product=1;A=0;V=0
    for e in T["edges"]:
        i=e[0]
        if e[9] and e[5]!=e[6]:
            r,v=e[14],e[13];Z=nodes[i+1]["shells"]
            lower=1+2**(r+1)*3**(v+1)
            assert Z["rank_lower"]==lower
            turnover*=Z["height_product"];rank_product*=lower;A+=r;V+=v
            switch.append(dict(clock=i,recharge=r,next_v3=v,height=Z["height_product"],lower=lower))
    assert A==T["recharge"] and H>=turnover>=rank_product>=2**(A+len(switch))*3**(V+len(switch))
    bound=None
    if len(set(xs))==len(xs):
        assert H*source**2*100**turns>=49**turns*factorial(turns)**2
        cap=occupation_cap(P)
        if cap["status"]=="certified":
            assert whole**9<=(Q(7,m[0])**9)*cap["bound9"]
        bound=dict(turnover_lower=Q(49,100)**turns*factorial(turns)**2/source**2,
                   real_cap=cap,support=support_floor(xs,letters))
    return dict(parent=P,terminal_pulse=end,source=source,K=K,cofactors=m,nodes=nodes,
                factorization=fac,net_primitive=primitive,prime_vector=vector if fac is not None else None,
                real_correction=whole,turnover=H,switches=switch,switch_height=turnover,
                switch_rank_lower=rank_product,distinct_bound=bound)
