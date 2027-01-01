"""TV: fixed-carrier moment/contact completion and marked Zappa differential.

All coefficients/positions are rational. Hidden kernel is not discarded.
No claim of physical observer dynamics, source access from mere neutrality,
continuation-tail exhaustion, or OT-08.
"""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from observational_succ.cucc import Context, CouplingSheet
from observational_succ.talisman_tensor import gamma_one, gamma_inverse
from observational_succ.talisman_existential import convolution, fold
from observational_succ.talisman_riemann_zappa import (
    frame_current, first_split, shell_weight, horizon_atlas)
from observational_succ.talisman_overlap import signed_taps
from observational_succ.duck_bbp import forcing
from observational_succ.talisman_origin_rigidity import raw_word
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_chronological import verify_tower

OFFSETS = (0, 3, 4, 5)
SOURCE = tuple(map(F, (4, -2, -1, -1)))
PARENT = "f4fcdb71b9d9cd73b88fc361f8aa7669acbb0c54"


def exact(x):
    if type(x) not in (int, F):
        raise ValueError("exact rational data required")
    return F(x)


def coefficients(a):
    a = tuple(map(exact, a))
    if len(a) != 4:
        raise ValueError("four fixed BBP slots required")
    return a


def nat(n, lower=1):
    if type(n) is not int or n < lower:
        raise ValueError("invalid marked integer")
    return n


def moments(a, q):
    a = coefficients(a)
    nat(q, 0)
    return tuple(sum((v * s**j for v, s in zip(a, OFFSETS)), F(0))
                 for j in range(q))


def force(a, n):
    a = coefficients(a)
    nat(n)
    return sum((v / (8*n-7+s) for v, s in zip(a, OFFSETS)), F(0))


def vecadd(a, b):
    return tuple(x+y for x, y in zip(a, b))


def vecsub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def solve_completion(visible, target_moments, contacts=()):
    """Affine solution in declared support; exact rank and full null basis.

    visible: mapping lane index -> known coefficient, not guessed coefficients.
    contacts: (absolute force clock, unwrapped full force value).
    The solver is not given SOURCE, and can reject incompatible redundant data.
    """
    if any(type(i) is not int or i not in range(4) for i in visible):
        raise ValueError("visible slots")
    visible = {i: exact(v) for i,v in visible.items()}
    hidden = tuple(i for i in range(4) if i not in visible)
    h = len(hidden)
    b = tuple(map(exact, target_moments))
    if len(b) > h:
        raise ValueError("moment count exceeds declared hidden dimension")
    cs = tuple((nat(n), exact(y)) for n,y in contacts)
    if len({n for n,y in cs}) != len(cs):
        raise ValueError("duplicate contact clock")
    v = tuple(visible.get(i, F(0)) for i in range(4))
    equations = [(tuple(F(s**j) for s in OFFSETS), y)
                 for j,y in enumerate(b)]
    equations += [(tuple(F(1,8*n-7+s) for s in OFFSETS), y)
                  for n,y in cs]
    matrix = [list(row[i] for i in hidden) +
              [y-sum((row[i]*v[i] for i in range(4)),F(0))]
              for row,y in equations]
    A = [row[:] for row in matrix]
    pivots = []
    for col in range(h):
        r = len(pivots)
        p = next((j for j in range(r,len(A)) if A[j][col]),None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        d = A[r][col]
        A[r] = [z/d for z in A[r]]
        for j in range(len(A)):
            if j != r:
                d = A[j][col]
                A[j] = [z-d*w for z,w in zip(A[j],A[r])]
        pivots.append(col)
    if any(not any(row[:h]) and row[h] for row in A):
        raise ValueError("incompatible boundary and contact")
    free = tuple(i for i in range(h) if i not in pivots)
    x = list(v)
    for j,i in enumerate(pivots):
        x[hidden[i]] = A[j][h]
    basis = []
    for k in free:
        z = [F(0)]*4
        z[hidden[k]] = F(1)
        for j,i in enumerate(pivots):
            z[hidden[i]] = -A[j][k]
        basis.append(tuple(z))
    assert len(pivots) == min(h,len(b)+len(cs))
    return dict(visible=v, hidden=hidden, moments=b, contacts=cs,
                matrix=tuple(map(tuple,matrix)), rref=tuple(map(tuple,A)),
                pivots=tuple(pivots), free=free, particular=tuple(x),
                kernel=tuple(basis), rank=len(pivots))


def polynomial_countermodel(hidden, q, clocks):
    """Independent residue construction P(x)/D(x), below contact threshold."""
    hidden = tuple(hidden)
    clocks = tuple(nat(n) for n in clocks)
    nat(q,0)
    if (len(set(hidden)) != len(hidden) or any(i not in range(4) for i in hidden)
            or len(set(clocks)) != len(clocks) or q+len(clocks)>=len(hidden)):
        raise ValueError("strictly underdetermined distinct chart required")
    return tuple(F(prod(-s-(8*n-7) for n in clocks),
                   prod(OFFSETS[j]-s for j in hidden if j!=i))
                 if i in hidden else F(0) for i,s in enumerate(OFFSETS))


def origin_prefix(a, nmax):
    """All actual/declared lane increments and their radix-16 origin states."""
    a = coefficients(a); nat(nmax)
    tape = tuple(tuple(v / (8*n-7+s) for v,s in zip(a,OFFSETS))
                 for n in range(1,nmax+1))
    lanes = tuple(gamma_one(tuple(row[i] for row in tape)) for i in range(4))
    total = gamma_one(tuple(sum(row,F(0)) for row in tape))
    assert gamma_inverse(total)==tuple(sum(row,F(0)) for row in tape)
    assert all(gamma_inverse(lane)==tuple(row[i] for row in tape)
               for i,lane in enumerate(lanes))
    assert total==tuple(sum(row,F(0)) for row in zip(*lanes))
    return dict(coeff=a, forces=tape, lanes=lanes, gamma=total)


def contact_from_gamma(prefix, clocks):
    """Extract full force from actual marked U_n and its marked predecessor."""
    u = (F(0),)+prefix["gamma"]
    return tuple((n,u[n]-16*u[n-1]) for n in clocks)


def marked_rail(a, start, H):
    """Absolute force clocks, full four-lane product ledger, local displacement."""
    a=coefficients(a);nat(start,0);nat(H)
    terms=[];rows=[]
    for t in range(1,H+1):
        n=start+t
        for i,s in enumerate(OFFSETS):
            v=a[i]/(8*n-7+s)
            rail,journal=convolution(((H-t,1),),((0,v),))
            terms.extend(rail)
            rows.append((n,i,s,8*n-7+s,v,rail,journal))
    merged=fold(terms)
    value=sum((F(16)**power*v for power,v in merged),F(0))
    assert value==gamma_one(tuple(force(a,n) for n in range(start+1,start+H+1)))[-1]
    return dict(coeff=a,start=start,H=H,rows=tuple(rows),folded=merged,value=value)


def section(frame, q, contacts=()):
    """Actual source frame and its neutral particular; retain unpaid kernel."""
    frame=tuple(frame)
    if len(set(frame))!=len(frame) or any(i not in range(4) for i in frame):
        raise ValueError("frame slots")
    z=solve_completion({i:SOURCE[i] for i in frame},moments(SOURCE,q),contacts)
    v=z["visible"]; c=vecsub(z["particular"],v); r=vecsub(SOURCE,z["particular"])
    assert vecadd(vecadd(v,c),r)==SOURCE
    assert not any(moments(r,q))
    assert all(force(r,n)==0 for n,y in z["contacts"])
    return dict(solution=z,explicit=v,boundary=c,residual=r)


def projection(a, hidden, q):
    """Lossy (counterfactual) section on its input, NOT an authentic frame change."""
    a=coefficients(a);hidden=tuple(hidden)
    if len(set(hidden))!=len(hidden) or any(i not in range(4) for i in hidden):
        raise ValueError("hidden slots")
    return solve_completion({i:v for i,v in enumerate(a) if i not in hidden},
                            moments(a,q))["particular"]


def residual_bound(a):
    """Explicit eventual asymptotic coefficient and derivative error envelope.

    x=8n-7, f(x)=sum a/(x+s); first nonzero moment q. Taylor remainder
    for f: S/x^(q+2), and for -f': (q+2)S/x^(q+3).
    """
    a=coefficients(a)
    q=next((j for j,m in enumerate(moments(a,4)) if m),None)
    if q is None:
        if any(a):raise ArithmeticError("Vandermonde failure")
        return dict(q=None,leading=F(0),S=F(0),x0=1)
    L=(-1)**q*moments(a,q+1)[q]
    S=sum((abs(v)*s**(q+1) for v,s in zip(a,OFFSETS)),F(0))
    cutoff=max(1,2*S/abs(L),F(2*(q+2),q+1)*S/abs(L))
    return dict(q=q,leading=L,S=S,x0=int(cutoff)+1)


def residual_echo(a,B,C,k):
    """Critical horizon for first unresolved boundary moment, exact scale bounds."""
    nat(B,2);nat(C,2);nat(k);z=residual_bound(a);q=z["q"]
    if q is None or k>B**(q+1) or 8*B-7<z["x0"]:
        raise ValueError("outside certified nonzero asymptotic domain")
    H=1
    while k*16**H<B**(q+1):H+=1
    if H>B:raise ValueError("window outside comparable shell")
    # x=8(n+t)-7; x in [B,8(C+1)B] throughout macro shell.
    # |df/dx| lower (q+1)|L|/(2 x^(q+2)); upper 3/2 same.
    # n -> n+1 integrates dx=8; gamma sum (16^H-1)/15.
    l=abs(z["leading"]);d=q+2
    lo=F(4*(q+1),16)*l/F((8*(C+1))**d*B)
    hi=F(12*(q+1)*16,15)*l/B
    n,m=B,C*B
    g=lambda n: sum((16**(H-t)*force(a,n+t) for t in range(1,H+1)),F(0))
    E=k*(g(m)-g(n))
    assert lo*(m-n)<=abs(E)<=hi*(m-n)
    assert (E>0)==(z["leading"]<0)
    return dict(coeff=coefficients(a),bound=z,B=B,C=C,k=k,H=H,
                echo=E,lo=lo,hi=hi,n=n,m=m)


def frame_atlas(frame,q,contacts,start,N,M,L,H=0):
    """Original source chart -> boundary -> kernel -> integer seam -> full, RZ.
    
    Source slot contact must agree with native authenticated force. All phase
    quotients/remainders are exact and unwrapped, including negative lanes.
    """
    nat(start);nat(N);nat(M);nat(L);nat(H,0)
    end=start+N-1
    frame=tuple(frame)
    T=conductor_tower(end);verify_tower(T)
    native=origin_prefix(SOURCE,end)
    contacts=tuple(contacts)
    if any(type(n) is not int or not 1<=n<=end for n,y in contacts):
        raise ValueError("contact outside paid source prefix")
    if contacts!=contact_from_gamma(native,tuple(n for n,y in contacts)):
        raise ValueError("unpaid contact")
    S=section(frame,q,contacts)
    components=tuple(origin_prefix(S[k],end) for k in ("explicit","boundary","residual"))
    rows=[];labels=[[] for _ in range(4)]
    for n in range(start,end+1):
        values=tuple(p["gamma"][n-1] for p in components)
        true=F(T[n].scaled,T[n].D)
        assert sum(values,F(0))==true==native["gamma"][n-1]
        floors=tuple(int(M*x//1) for x in values)
        rem=tuple(M*x-y for x,y in zip(values,floors))
        seam=int(sum(rem,F(0))//1)
        assert 0<=seam<=2
        word=raw_word(n,T[n].D,T[n].scaled,M)
        unwrapped=(floors[0],sum(floors[:2]),sum(floors),sum(floors)+seam)
        assert unwrapped[-1]==word.quotient
        for a,x in zip(labels,unwrapped):a.append(x%M)
        rows.append(dict(clock=n,values=values,floors=floors,remainder=rem,
                         seam=seam,unwrapped=unwrapped,word=word,
                         native=(T[n].D,T[n].scaled),components=S))
    atlases=tuple(horizon_atlas(a,L,M,H,start=start) for a in labels)
    pairs=tuple((n,m) for n,m,c in atlases[-1].pairs)
    depth=atlases[-1].depth
    pairrows=[]
    # Build actual pair equality currents on each dyadic aperture.
    currents={}
    for stage in range(3):
        for j in range(depth+1):
            before={n:labels[stage][n-start]%2**j for n in range(start,end+1)}
            after={n:labels[stage+1][n-start]%2**j for n in before}
            currents[stage,j]=frame_current(before,after,pairs)
    for i,(n,m) in enumerate(pairs):
        gaps=tuple(a[m-start]-a[n-start] for a in labels)
        cuts=tuple(first_split(a[n-start],a[m-start],depth) for a in labels)
        shells=tuple(tuple(shell_weight(c,j,depth) for j in range(1,depth+1)) for c in cuts)
        increments=tuple(tuple(2**j*currents[s,j][i][-1]-
                              2**(j-1)*currents[s,j-1][i][-1]
                              for j in range(1,depth+1)) for s in range(3))
        for s in range(3):
            assert increments[s]==vecsub(shells[s+1],shells[s])
        net=vecsub(shells[-1],shells[0])
        assert net==tuple(map(sum,zip(*increments)))
        assert all(abs(net[j])<=sum(abs(a[j]) for a in increments) for j in range(depth))
        # Independent primitive character sum by divisibility, no float.
        assert all(shells[s][j-1]==2**j*int(gaps[s]%2**j==0)-
                   2**(j-1)*int(gaps[s]%2**(j-1)==0)
                   for s in range(4) for j in range(1,depth+1))
        pairrows.append(dict(pair=(n,m),gaps=gaps,cuts=cuts,shells=shells,
                             increments=increments,net=net,
                             currents=tuple(tuple(currents[s,j][i] for j in range(depth+1))
                                            for s in range(3))))
    norm=F(2,N*L)
    net=tuple(norm*sum(r["net"][j] for r in pairrows) for j in range(depth))
    increments=tuple(tuple(norm*sum(r["increments"][s][j] for r in pairrows)
                           for j in range(depth)) for s in range(3))
    variation=tuple(tuple(norm*sum(abs(r["increments"][s][j]) for r in pairrows)
                          for j in range(depth)) for s in range(3))
    assert net==vecsub(atlases[-1].signed,atlases[0].signed)
    assert all(increments[s]==vecsub(atlases[s+1].signed,atlases[s].signed) for s in range(3))
    # CUCC support on actual marks, no replacement by Cartesian-product marginals.
    sheet=CouplingSheet(Context("BBP original-zero",PARENT,str((tuple(frame),q,M,start))),
                        tuple((r["clock"],r["unwrapped"][0]%M,
                               (r["floors"][1],r["floors"][2],r["seam"])) for r in rows))
    for n,s,f in sheet.rows:
        assert (s+sum(f))%M==labels[-1][n-start]
    return dict(section=S,rows=tuple(rows),labels=tuple(map(tuple,labels)),
                atlases=atlases,pairs=tuple(pairrows),net=net,increments=increments,
                variation=variation,sheet=sheet,native_prefix=native,
                native_tower=T,component_prefixes=components)


def weighted_section(weights,pivots):
    """Continuous affine mask chart sampled over Q, fixed boundary moment rank.

    The declared completion section puts its corrective term on the pivot
    lanes. A pivot need not be a wholly hidden lane for a weighted chart.
    """
    w=coefficients(weights);pivots=tuple(pivots)
    if any(not 0<=x<=1 for x in w) or not pivots or len(set(pivots))!=len(pivots):
        raise ValueError("weight/pivot chart")
    v=tuple(x*y for x,y in zip(w,SOURCE));q=len(pivots)
    target=vecsub(moments(SOURCE,q),moments(v,q))
    sol=solve_completion({i:F(0) for i in range(4) if i not in pivots},target)
    c=sol["particular"];r=vecsub(SOURCE,vecadd(v,c))
    assert not any(moments(r,q))
    return dict(weights=w,pivots=pivots,visible=v,completion=c,residual=r,solution=sol)


def weighted_differential(before,after):
    """Exact finite form of dc=-R B dv; same pivot and boundary."""
    if before["pivots"]!=after["pivots"]:raise ValueError("fixed section required")
    p=before["pivots"];q=len(p)
    dv=vecsub(after["visible"],before["visible"])
    dc=vecsub(after["completion"],before["completion"])
    dr=vecsub(after["residual"],before["residual"])
    predicted=solve_completion({i:F(0) for i in range(4) if i not in p},
                               tuple(-v for v in moments(dv,q)))["particular"]
    assert predicted==dc and vecadd(vecadd(dv,dc),dr)==(F(0),)*4
    return dict(dv=dv,dc=dc,dr=dr,predicted=predicted)
