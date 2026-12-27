"""Literal four-pole CUCC source resolvent; exact rational moments only."""
from fractions import Fraction as Q
from math import prod,factorial
from functools import lru_cache
from redistribution import natural,force,B

LANES=((0,4),(3,-2),(4,-1),(5,-1))

def lane_force(n,d,c):
    natural(n)
    return Q(c,8*n+d+1)

def force_moment(n):
    return sum((lane_force(n,d,c) for d,c in LANES),Q())

@lru_cache(None)
def lane_box(n,J,d,c):
    """Bounds on each *signed* resolvent moment, J geometric terms."""
    natural(n);natural(J)
    s=sum((Q(c,8*(n+k)+d+1)/B**(k+1) for k in range(J)),Q())
    e=Q(c,8*(n+J)+d+1)/((B-1)*B**J)
    return (s,s+e) if e>=0 else (s+e,s)

def marked_seed(J):
    return [{"offset":d,"residue":c,"accrued":"0","future":[str(a) for a in lane_box(0,J,d,c)]}
            for d,c in LANES]

def joint_box(n,J):
    """Sharper total bound from literal source cancellation, no lane erased."""
    natural(n);natural(J)
    s=sum((force(n+k+1)/B**(k+1) for k in range(J)),Q())
    return s,s+force(n+J+1)/((B-1)*B**J)

def beta_lane(n,k,d,c):
    """Integral c t^(8n+d) (1-t^8)^k dt, via beta product."""
    natural(n);natural(k)
    return Q(c*factorial(k)*8**k,prod(8*(n+j)+d+1 for j in range(k+1)))

def beta_direct(n,k,d,c):
    from math import comb
    return sum(((-1)**j*comb(k,j)*lane_force(n+j,d,c) for j in range(k+1)),Q())

def moment_difference_box(n,k,J):
    """Positive source finite differences, then geometric resolvent."""
    natural(n);natural(k);natural(J)
    p=lambda m:sum((beta_lane(m,k,d,c) for d,c in LANES),Q())
    a=sum((p(n+i)/B**(i+1) for i in range(J)),Q())
    # Positive integrand, q in [0,1]: p reduces with increasing m.
    return a,a+p(n+J)/((B-1)*B**J)

def weighted_mellin(n,k,g,p=0):
    """Unnormalized moment of x^p on RG's authentic x=−log(t) filter."""
    natural(n);natural(k,1);natural(g,1);natural(p)
    return Q(factorial(p),B)*sum((B**(g-1-j)*c*(
        Q(1,(8*(n+j)+d+1)**(p+1))-
        Q(1,(8*(n+j+k)+d+1)**(p+1)))
        for j in range(g) for d,c in LANES),Q())

def integer_response(n,k,g,p):
    natural(p,1)
    return Q(2*(8*n+1)**p,factorial(p+2))*weighted_mellin(n,k,g,p)/weighted_mellin(n,k,g,0)

def solve_four(indices,values):
    """Recover signed residue vector when the four offsets are specified."""
    if len(indices)!=4 or len(set(indices))!=4 or len(values)!=4:
        raise ValueError("four distinct marked indices")
    for n in indices:natural(n)
    a=[[Q(1,8*n+d+1) for d,c in LANES]+[Q(v)] for n,v in zip(indices,values)]
    for i in range(4):
        z=next((j for j in range(i,4) if a[j][i]),None)
        if z is None:raise ValueError("singular pole chart")
        a[i],a[z]=a[z],a[i]
        scale=a[i][i];a[i]=[x/scale for x in a[i]]
        for j in range(4):
            if j!=i:
                z=a[j][i];a[j]=[x-z*y for x,y in zip(a[j],a[i])]
    return tuple(row[-1] for row in a)

def pole_probe(parent):
    seed=marked_seed(20)
    lo,hi=joint_box(0,20)
    independent=(sum(Q(x["future"][0]) for x in seed),sum(Q(x["future"][1]) for x in seed))
    assert independent[0]<=lo<hi<=independent[1]
    beta_checks=[]
    for n,k in ((0,0),(0,1),(5,4),(23,9),(71,15)):
        vs=[beta_lane(n,k,d,c) for d,c in LANES]
        assert vs==[beta_direct(n,k,d,c) for d,c in LANES]
        assert sum(vs)>0
        a,b=moment_difference_box(n,k,7)
        assert 0<a<b
        beta_checks.append(dict(n=n,k=k,signed_lane_moments=list(map(str,vs)),resolvent_box=[str(a),str(b)]))
    recovery=[]
    for ns in ((0,1,2,3),(5,11,29,97),(101,167,239,313)):
        vs=[force_moment(n) for n in ns]
        assert solve_four(ns,vs)==tuple(c for d,c in LANES)
        bad=vs[:];bad[2]+=Q(1,65537)
        wrong=solve_four(ns,bad)
        fresh=max(ns)+17
        predicted=sum((Q(c,8*fresh+d+1) for (d,_),c in zip(LANES,wrong)),Q())
        assert predicted!=force_moment(fresh)
        recovery.append(dict(indices=ns,values=list(map(str,vs)),mutant=list(map(str,wrong)),holdout=fresh,
                             mutation_gap=str(predicted-force_moment(fresh))))
    gamma=[]
    for n,k,g in ((0,1,1),(11,3,2),(41,7,3),(131,16,4),(227,2,5)):
        mass=weighted_mellin(n,k,g)
        assert mass==parent.rectangle(n,k,g)["mass"]>0
        r=[integer_response(n,k,g,p) for p in (1,2,5,7)]
        assert r==[parent.integer_mellin(n,k,g,p)[0] for p in (1,2,5,7)]
        gamma.append(dict(n=n,k=k,g=g,mass=str(mass),integer_mellin=list(map(str,r))))
    return dict(seed=seed,joint_seed=[str(lo),str(hi)],
                independent_signed_seed=list(map(str,independent)),beta=beta_checks,residue_recovery=recovery,
                gamma=gamma)
