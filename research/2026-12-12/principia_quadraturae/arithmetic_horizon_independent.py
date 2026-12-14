"""Exact arithmetic absorption fibers and covariant conditional Gram tests."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import product
from math import comb
import json

def T(n): return (3*n+1)//2 if n&1 else n//2

def forward(n,m):
    x=n;bits=[];B=0
    for j in range(m):
        e=x&1;bits.append(e);B=3**e*B+e*2**j;x=T(x)
    return x,tuple(bits),sum(bits),B

def inv_choices(y):
    out=[]
    for a in range(1,7):
        q,r=divmod(2**a*y-1,3)
        if not r and q>0 and q%3:out.append((a,q))
    assert len(out)==2 and out[0][0]<=4 and out[1][0]<=6
    return out

def emit(y,s,m):
    # Backwards chronological list, ordered low/high at every actual node.
    out={}
    for choices in product((0,1),repeat=s):
        if 4*s+2*sum(choices)>m:continue
        x=y;g=[]
        for c in choices:
            a,x=inv_choices(x)[c];g.append(a)
        n=x<< (m-sum(g));assert n not in out
        word=(0,)*(m-sum(g))+tuple(e for a in reversed(g) for e in (1,)+(0,)*(a-1))
        out[n]=word
    return out

def moments(vals):
    W=sum(w for x,w in vals);b=sum(w*x for x,w in vals);a=sum(w*x*x for x,w in vals)
    return a,b,W

def det(g):a,b,c=g;return a*c-b*b

def push(g,a,b):u,v,w=g;return a*u+2*b*v+b*b*w/a, v+b*w/a,w/a

def split(vals,labels):
    groups=defaultdict(list)
    for (x,w),key in zip(vals,labels):groups[key].append((x,w))
    visible=[];hidden=Q(0)
    for g in groups.values():
        a,b,c=moments(g);visible.append((b/c,c));hidden+=a-b*b/c
    full=moments(vals);obs=moments(visible)
    assert full[1:]==obs[1:] and full[0]==obs[0]+hidden
    assert det(full)==det(obs)+full[2]*hidden
    return full,obs,hidden

def main():
    counts=Counter();profiles=[]
    for y in range(1,2001):
        if y%3:inv_choices(y);counts['branch']+=1
    for s in range(1,9):
        G=3**s
        for m in sorted({4*s,5*s,6*s}):
            X=2**m;r=(m-4*s)//2;expected=sum(comb(s,i) for i in range(min(s,r)+1))
            for y in (1,G+1,G+2,2*G-1):
                data=emit(y,s,m);assert len(data)==expected
                ns=sorted(data);bs=[]
                for n in ns:
                    z,w,k,B=forward(n,m)
                    assert (z,w,k)==(y,data[n],s) and G*n+B==X*y
                    assert all(forward(n,m+d)[0]==forward(y,d)[0] for d in (0,1,7))
                    if y>=G:assert X<=n<2*X
                    bs.append(B);counts['merger_words']+=1;counts['suffix']+=3
                W=Q(1,len(ns));a=Q(G,X)
                source=[(Q(n),W) for n in ns];carries=[(Q(b),W) for b in bs]
                full,obs,hidden=split(source,[y]*len(ns))
                assert det(obs)==0 and det(full)==det(moments(carries))/G**2
                assert det(full)>=Q(len(ns)**2-1,12)
                compensated=moments([(a*n,W/a) for n in ns]);assert det(compensated)==det(full)
                counts['merger_fibers']+=1
            profiles.append(dict(s=s,m=m,guaranteed=expected))
    # Independent brute shell replay for complete small actual fibers.
    for m in range(1,13):
        groups=defaultdict(list)
        for n in range(2**m,2**(m+1)):
            y,w,s,B=forward(n,m);groups[s,y].append(n);counts['shell_sources']+=1
        for s in range(1,m//4+1):
            G=3**s;expected=sum(comb(s,i) for i in range(min(s,(m-4*s)//2)+1))
            for y in range(G,2*G):
                if y%3:
                    assert len(groups[s,y])>=expected;counts['lower_bound_cells']+=1
    # Exact weighted conditional mass splitting, affine changes and nested screens.
    for D in range(1,61):
        vals=[(Q(h),Q(1,D)) for h in range(D)]
        for M in range(1,D+4):
            full,obs,hidden=split(vals,[h%M for h in range(D)])
            q,r=divmod(D,M);cube=(M-r)*q**3+r*(q+1)**3
            assert det(full)==Q(D*D-1,12)
            assert hidden==Q(M*M*(cube-D),12*D)
            assert det(obs)==det(full)-hidden
            for a,b in ((Q(3,2),Q(1,2)),(Q(5,7),Q(-4,3))):
                vv=[(a*x+b,w/a) for x,w in vals]
                f,o,h=split(vv,[i%M for i in range(D)])
                assert f==push(full,a,b) and o==push(obs,a,b)
                assert det(f)-det(o)==det(full)-det(obs)
                counts['frame_checks']+=1
            # A further binary report refines the partition; hidden variance cannot increase.
            _,obs2,h2=split(vals,[i%(2*M) for i in range(D)])
            assert h2<=hidden and det(obs2)>=det(obs)
            counts['mixed_screens']+=1
    # A counterexample to naive endpoint variance monotonicity at equal m,s.
    u=forward(5,2);v=forward(6,2);assert u[2]==v[2]==1
    assert det(moments([(Q(u[0]),Q(2,3)),(Q(v[0]),Q(2,3))]))>det(moments([(Q(5),Q(1,2)),(Q(6),Q(1,2))]))
    # Same variance, different entropy: uniform ±1 versus 0 (1/2), ±sqrt(2) inadmissible;
    # instead ±2 with probabilities 1/8 each and zero with 3/4; translate by 3.
    a=[(Q(2),Q(1,2)),(Q(4),Q(1,2))];b=[(Q(1),Q(1,8)),(Q(3),Q(3,4)),(Q(5),Q(1,8))]
    assert moments(a)==moments(b) and det(moments(a))==1
    print(json.dumps(dict(counts=counts,profiles=profiles),indent=2))

if __name__=='__main__':main()
