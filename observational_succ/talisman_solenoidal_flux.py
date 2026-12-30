"""Paid Eisenstein cover and empirical polynomial-shell phase flux.

Ambient Haar orthogonality is not a selected chronological estimate.
The native marked primary/complement pair, not a resampled deck, is used.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt

from observational_succ.talisman_activation import native_birth, quantized_intervals, energy_intervals
from observational_succ.talisman_existential import origin_ledger
from observational_succ.talisman_holography import birth_taylor_error, exact_projection
from observational_succ.talisman_recursive import phase_table
from observational_succ.talisman_tensor import source_states


def e_norm(p):
    a,b=p
    return a*a-a*b+b*b


def rotate(p,k):
    a,b=p
    for _ in range(k%3):a,b=-b,a-b
    return a,b


def ternary_fourier(values):
    """Exact normalized three-sheet Fourier transform in Q(omega)."""
    v=tuple(tuple(map(F,p)) for p in values)
    if len(v)!=3:raise ValueError("three sheets")
    c=tuple(tuple(sum(rotate(p,-j*k)[i] for j,p in enumerate(v))/3 for i in (0,1)) for k in range(3))
    inv=tuple(tuple(sum(rotate(p,j*k)[i] for k,p in enumerate(c)) for i in (0,1)) for j in range(3))
    assert inv==v
    assert sum(e_norm(p) for p in c)==sum(e_norm(p) for p in v)/3
    return c


def v3(n):
    if not n: raise ValueError("zero has infinite valuation")
    k=0
    while n%3==0: n//=3; k+=1
    return k


def eisenstein_label(pair,m):
    """Canonical coset of beta^m O in coefficient chart, beta=1-omega."""
    if m<0: raise ValueError("depth")
    a,b=pair; h=m//2; q=3**h
    A,a0=divmod(a,q); B,b0=divmod(b,q)
    return (a0,b0,(A+B)%3) if m%2 else (a0,b0)


def representative(label,m):
    if m<0 or len(label)!=2+m%2: raise ValueError("label")
    q=3**(m//2)
    a,b=label[:2]
    if not (0<=a<q and 0<=b<q) or (m%2 and not 0<=label[2]<3):
        raise ValueError("label range")
    return (a+q*label[2],b) if m%2 else (a,b)


def lift_children(label,m):
    """Three actual cosets over label, not three independent samples."""
    a,b=representative(label,m)
    if m%2==0:
        q=3**(m//2); shifts=((0,0),(q,0),(2*q,0))
    else:
        q=3**(m//2); shifts=((0,0),(q,-q),(2*q,-2*q))
    cs=tuple(eisenstein_label((a+x,b+y),m+1) for x,y in shifts)
    assert len(set(cs))==3
    assert all(eisenstein_label(representative(c,m+1),m)==label for c in cs)
    return cs


def scalar_transport(label,m,a,force):
    x,y=representative(label,m);f,g=force
    return eisenstein_label((a*x+f,a*y+g),m)


def character_descends(D,h,m,d=1):
    """exp(2 pi i h(a+b)/D) on O/(d beta^m O), d coprime to 3."""
    if D<1 or m<0 or d<1 or gcd(d,3)!=1:raise ValueError("conductor")
    return (h*d*3**((m+1)//2))%D==0


def mixed_label(pair,m,d):
    if d<1 or gcd(d,3)!=1: raise ValueError("prime-to-3 conductor")
    return eisenstein_label(pair,m),tuple(x%d for x in pair)


def occupancy_cap(m,v):
    if min(m,v)<0:raise ValueError("depth")
    return 3**((m+1)//2+max(m//2-v,0))


@dataclass(frozen=True)
class Deck:
    D:int
    Q:int
    v:int
    d:int
    start:int
    end:int
    pairs:tuple
    forces:tuple
    marks:tuple
    origin:tuple


def primary_complement(o,scaled=None):
    vals=source_states(o) if scaled is None else tuple(scaled)
    if len(vals)!=o.N:raise ValueError("wrong overlap")
    pairs=[];marks=[];forces=[]
    for n,z in zip(range(o.start,o.end+1),vals):
        if (z-o.scaled[n])%o.Q:raise ValueError("changed primary bank")
        primary=tuple(o.D*p.primary(n) for p in o.ports)
        assert all(a.denominator==1 for a in primary)
        a=sum(map(int,primary));b=z-a
        assert a%(3**v3(o.D))==0
        pairs.append((a,b))
        wind,rem=divmod(z,o.D);comp,prime=divmod(rem,o.Q)
        assert z==(wind*o.L+comp)*o.Q+prime
        marks.append((n,z,primary,wind,comp,prime,tuple((p.p,p.order,p.label(n),z%p.p) for p in o.ports)))
        if n>o.start:
            f=o.D*o.force(n)
            assert f.denominator==1
            old=pairs[-2]
            if (a,b)!=(16*old[0],16*old[1]+f):raise ValueError("changed Gamma")
            forces.append((n,0,int(f),o.taps[n]))
    v=v3(o.D);d=o.D//3**v
    assert o.D%2 and gcd(d,3)==1 and d%o.Q==0
    return Deck(o.D,o.Q,v,d,o.start,o.end,tuple(pairs),tuple(forces),tuple(marks),origin_ledger(o,vals))


@lru_cache(maxsize=4096)
def moment_inverse(indices,degree):
    r=min(len(indices),degree+1)
    # Actual elapsed positions, not ranks in a sparse cell.
    G=tuple(tuple(sum(j**(a+b) for j in indices) for b in range(r)) for a in range(r))
    M=[[F(x) for x in row]+[F(i==j) for j in range(r)] for i,row in enumerate(G)]
    for i in range(r):
        k=next(j for j in range(i,r) if M[j][i])
        M[i],M[k]=M[k],M[i];u=M[i][i];M[i]=[x/u for x in M[i]]
        for j in range(r):
            if i!=j:
                u=M[j][i];M[j]=[x-u*y for x,y in zip(M[j],M[i])]
    inv=tuple(tuple(row[r:]) for row in M)
    assert all(sum(G[i][k]*inv[k][j] for k in range(r))==int(i==j) for i in range(r) for j in range(r))
    return G,inv


def partition(pairs,L,m=None,d=None):
    if not pairs or L<1 or (m is None and d is not None):raise ValueError("partition")
    g=defaultdict(list)
    for j,pair in enumerate(pairs):
        mark=() if m is None else eisenstein_label(pair,m) if d is None else mixed_label(pair,m,d)
        g[(j//L,mark)].append(j)
    return tuple(tuple(v) for v in g.values())


def sq(v):
    return sum((a*a+b*b for a,b in v),F(0))/len(v)


def minus(u,v):
    return tuple((a-c,b-d) for (a,b),(c,d) in zip(u,v))


def bilinear(u,v):
    n=len(u);assert n==len(v)
    return (sum((a*c-b*d for (a,b),(c,d) in zip(u,v)),F(0))/n,
            sum((a*d+b*c for (a,b),(c,d) in zip(u,v)),F(0))/n)


def project(vec,cells,degree,L):
    if sorted(j for cell in cells for j in cell)!=list(range(len(vec))) or degree<0:
        raise ValueError("incomplete partition")
    out=[None]*len(vec);marks=[];rank=0
    for cell in cells:
        block=cell[0]//L
        if any(j//L!=block for j in cell):raise ValueError("cross-block")
        indices=tuple(j-block*L for j in cell)
        G,inv=moment_inverse(indices,degree);r=len(G);rank+=r
        moments=tuple(tuple(sum((vec[j][c]*x**a for j,x in zip(cell,indices)),F(0)) for a in range(r)) for c in (0,1))
        coeff=tuple(tuple(sum((a*b for a,b in zip(row,mm)),F(0)) for row in inv) for mm in moments)
        for j,x in zip(cell,indices):
            out[j]=tuple(sum((v*x**a for a,v in enumerate(c)),F(0)) for c in coeff)
        marks.append((cell,indices,G,moments,coeff))
    out=tuple(out);assert sq(out)+sq(minus(vec,out))==sq(vec)
    return out,rank,tuple(marks)


def filtration(pairs,L,m,d):
    cells=[partition(pairs,L)]
    cells.extend(partition(pairs,L,j) for j in range(1,m+1))
    cells.append(partition(pairs,L,m,d))
    for parent,child in zip(cells,cells[1:]):
        ids={j:i for i,c in enumerate(parent) for j in c}
        assert all(len({ids[j] for j in c})==1 for c in child)
    return tuple(cells)


def decompose(vec,cells,L,degree=2):
    vec=tuple(tuple(map(F,x)) for x in vec)
    prev=((F(0),F(0)),)*len(vec);rows=[];rprev=0
    for C in cells:
        p,r,marks=project(vec,C,degree,L);diff=minus(p,prev)
        assert sq(p)==sq(prev)+sq(diff) and r>=rprev
        rows.append((diff,sq(diff),r-rprev,r,marks))
        prev=p;rprev=r
    diff=minus(vec,prev);rows.append((diff,sq(diff),len(vec)-rprev,len(vec),()))
    assert sum(r[1] for r in rows)==sq(vec) and sum(r[2] for r in rows)==len(vec)
    assert tuple(tuple(sum(r[0][j][c] for r in rows) for c in (0,1)) for j in range(len(vec)))==vec
    return tuple(rows)


def phases(intervals,k,grid):
    z,H,e=quantized_intervals(intervals);tab,S,eps=phase_table(grid)
    vec=tuple(tuple(F(a,S) for a in tab[((k*v)%H)*grid//H]) for v in z)
    eta=2*(eps+8*abs(k)*e)
    return vec,eta,z,H,e


def energy_band(E,eta):
    debt=eta*(2+eta)
    return max(F(0),E-debt),min(F(1),E+debt)


def root_upper(x,S=10**12):
    if x<0:raise ValueError("negative variance")
    x=F(x);a=(x.numerator*S*S+x.denominator-1)//x.denominator
    r=isqrt(a)
    return F(r+(r*r<a),S)


def shell_bound(w,z,eta_w,eta_z,L,cells,analytic=None,terminal_exact=False):
    W=decompose(w,cells,L);Z=decompose(z,cells,L)
    # Real projection, complex bilinear average: cross-grade terms vanish.
    pairs=tuple(bilinear(a[0],b[0]) for a,b in zip(W,Z))
    assert tuple(sum(p[c] for p in pairs) for c in (0,1))==bilinear(w,z)
    wb=[energy_band(a[1],eta_w) for a in W];zb=[energy_band(a[1],eta_z) for a in Z]
    if terminal_exact:
        assert W[-1][1]<=eta_w**2
        wb[-1]=(F(0),F(0))
    if analytic is not None:
        zb[1:]=[(a,min(b,analytic)) for a,b in zb[1:]]
        assert all(a<=b for a,b in zb)
    # Bound every shell separately and compare with the aggregate HA split.
    upper=sum(root_upper(a[1]*b[1]) for a,b in zip(wb,zb))
    residual=min(F(1)-zb[0][0],sum(b[1] for b in zb[1:]))
    if analytic is not None:residual=min(residual,analytic)
    coarse=root_upper(wb[0][1]*zb[0][1])+root_upper((1-wb[0][0])*residual)
    return {"upper":min(F(1),upper**2,coarse**2),"shell_upper":min(F(1),upper**2),
            "coarse_upper":min(F(1),coarse**2),"origin_bands":tuple(wb),"birth_bands":tuple(zb),
            "W":W,"Z":Z,"signed_products":pairs,"approx_product":bilinear(w,z)}


def affine_leakage(B,t,k,L):
    """Squared constant and affine birth residual bounds, RC derivative."""
    if min(B,k,L)<1 or t<0:raise ValueError("age/domain")
    a=F(k*16**t,B**2);q=F(L-1,B)
    return min(F(1),(a*q/4)**2),min(F(1),(q*q*(F(3,4)*a+a*a/16)/2)**2)


def weighted_affine(w,eta,B,t,k,L,root_cells):
    c,rc,cm=project(w,root_cells,0,L)
    p,rp,pm=project(w,root_cells,1,L)
    slope=minus(p,c);assert sq(c)+sq(slope)==sq(p)
    H=energy_band(sq(c),eta);S=energy_band(sq(slope),eta)
    d1,d2=affine_leakage(B,t,k,L)
    upper=min(F(1),3*(H[1]+d1*S[1]+d2))
    return {"mean":H,"slope":S,"mean_rank":rc,"slope_rank":rp-rc,
            "d1":d1,"d2":d2,"upper":upper,"marks":(cm,pm),"raw":(sq(c),sq(slope))}


def native_flux(o,B,N,t,K,L,*,scaled=None,grid=2048,order=4):
    deck=primary_complement(o,scaled);vals=source_states(o) if scaled is None else tuple(scaled)
    if not 1<=N<=B or not deck.start<=B<=B+N-1+t<=deck.end or K<1:raise ValueError("unpaid window")
    rows=tuple(native_birth(o,n,t,vals,order) for n in range(B,B+N))
    pairs=tuple(tuple(16**t*x for x in deck.pairs[r.n-deck.start]) for r in rows)
    for pair,r in zip(pairs,rows):
        assert F(sum(pair),deck.D)==r.inherited
        a,b=pair;end=deck.pairs[r.n+t-deck.start]
        assert end==(a,b+deck.D*r.local_bridge)
    depth=2*deck.v
    cells=filtration(pairs,L,depth,deck.d)
    # Origin is exactly a character on terminal mixed quotient.
    assert character_descends(deck.D,1,depth,deck.d)
    for cell in cells[-1]:
        assert len({sum(pairs[j])%deck.D for j in cell})==1
    primary=tuple(sum(p)%deck.Q for p in pairs)
    mult=max(Counter(primary).values())
    actual=energy_intervals(tuple(r.completed for r in rows),K,grid)
    rel=tuple(r.relative for r in rows);output=[]
    for k in range(1,K+1):
        w,ew,*wm=phases(tuple((r.inherited,r.inherited) for r in rows),k,grid)
        z,ez,*zm=phases(rel,k,grid)
        analytic=birth_taylor_error(B,t,k,L)
        q=shell_bound(w,z,ew,ez,L,cells,analytic,True)
        E,rank,_,_=exact_projection(tuple(a for a,b in w),tuple(b for a,b in w),L,2)
        assert (q["W"][0][1],q["W"][0][3])==(E,rank)
        assert actual[2][k-1][-2]<=q["upper"]
        af=weighted_affine(w,ew,B,t,k,L,cells[0])
        assert actual[2][k-1][-2]<=af["upper"]
        q.update({"affine":af,"k":k,"phase_marks":(wm,zm),"errors":(ew,ez),"analytic":analytic,
                  "pure_descends":tuple(character_descends(deck.D,k*16**t,j) for j in range(depth+1))})
        output.append(q)
    ranks=tuple(r[2] for r in output[0]["W"])
    occupancy=tuple((m,len({eisenstein_label(p,m) for p in pairs}),occupancy_cap(m,deck.v)) for m in range(depth+1))
    assert all(a<=b for _,a,b in occupancy)
    return {"deck":deck,"birth_rows":rows,"pairs":pairs,"cells":cells,"occupancy":occupancy,
            "actual":actual,"trace_shells":tuple(min(F(1),F(mult*r,N)) for r in ranks),
            "rank_increments":ranks,"primary_labels":primary,"max_primary_fiber":mult,
            "modes":tuple(output),"B":B,"N":N,"t":t,"K":K,"L":L}
