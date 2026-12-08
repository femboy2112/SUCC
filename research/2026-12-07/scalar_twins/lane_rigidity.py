"""Full-support cancellations, Hankel rephasing, endpoint and boundary zoom."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, floor
import json

EXPONENTS = (0, 3, 4, 5)
TRUE = (4, -2, -1, -1)
REFLECTED = (4, 2, -1, 1)


def rank(matrix, prime=None):
    rows = [[Q(v) if prime is None else v % prime for v in row] for row in matrix]
    pivot = 0
    for col in range(len(rows[0])):
        i = next((i for i in range(pivot,len(rows)) if rows[i][col]), None)
        if i is None:
            continue
        rows[pivot], rows[i] = rows[i], rows[pivot]
        unit = rows[pivot][col]
        for i in range(pivot+1,len(rows)):
            multiple = rows[i][col]/unit if prime is None else rows[i][col]*pow(unit,-1,prime)%prime
            rows[i] = [a-multiple*b if prime is None else (a-multiple*b)%prime
                       for a,b in zip(rows[i],rows[pivot])]
        pivot += 1
        if pivot==len(rows):
            break
    return pivot


def coefficient(weights, m):
    block, e = divmod(m,8)
    return Q(weights[EXPONENTS.index(e)],16**(block+1)) if e in EXPONENTS else 0


def hankel(weights, n):
    return [[coefficient(weights,i+j) for j in range(n)] for i in range(n)]


def root_tests():
    checks = []
    for p in [97,193,257]:
        sqrt2 = next(z for z in range(p) if z*z%p==2)
        unity = next(z for z in range(1,p) if pow(z,4,p)==p-1)
        roots=[sqrt2*pow(unity,i,p)%p for i in range(8)]
        rows=[[pow(r,e,p) for e in EXPONENTS] for r in roots]
        from_minors={tuple(ix) for ix in combinations(range(8),4)
                     if rank([rows[i] for i in ix],p) < 4}
        full_support=set()
        for ix in from_minors:
            # Full support exists if deleting any column preserves the rank over
            # these large fields. The kernel is then not a union of 4 hyperplanes.
            mat=[rows[i] for i in ix]
            if all(rank([row[:j]+row[j+1:] for row in mat],p)==rank(mat,p) for j in range(4)):
                full_support.add(ix)
        orbit=set()
        for k in range(8):
            w=[v*pow(unity,k*e,p)%p for v,e in zip(TRUE,EXPONENTS)]
            orbit.add(tuple(i for i,row in enumerate(rows) if sum(a*b for a,b in zip(row,w))%p==0))
        assert len(orbit)==8 and orbit==full_support
        checks.append(dict(prime=p,root_quads=70,full_support_minimizers=len(orbit)))
    return checks


def enclosed_mass(w, h, cutoff=Q(1), blocks=14):
    value=Q(0)
    for k in range(blocks):
        for a,e in zip(w,EXPONENTS):
            power=h+8*k+e+1
            value+=a*cutoff**power/(16**(k+1)*power)
    assert value>0
    return value,value/(1-Q(1,16**blocks))


def ratio(u,v):
    return u[0]/v[1],u[1]/v[0]


def rounded(bounds):
    precision=10**10
    return [floor(precision*bounds[0]),ceil(precision*bounds[1])]


def arctan_reciprocal(q, terms):
    s=sum(Q((-1)**i,q**(2*i+1)*(2*i+1)) for i in range(terms))
    final=s+Q((-1)**terms,q**(2*terms+1)*(2*terms+1))
    return min(s,final),max(s,final)


def endpoints():
    true=enclosed_mass(TRUE,0,blocks=30)
    reflected=enclosed_mass(REFLECTED,0,blocks=30)
    a,b=arctan_reciprocal(5,50),arctan_reciprocal(239,15)
    pi=(16*a[0]-4*b[1],16*a[1]-4*b[0])
    # log(5)=2 atanh(2/3); bound its geometric remainder without floats.
    x,terms=Q(2,3),120
    f=sum(x**(2*i+1)/(2*i+1) for i in range(terms))
    g=f+x**(2*terms+1)/((2*terms+1)*(1-x*x))
    a=arctan_reciprocal(3,50)
    twin=(4*(f+a[0]),4*(g+a[1]))
    for integral,target in [(true,pi),(reflected,twin)]:
        assert max(16*integral[0],target[0])<=min(16*integral[1],target[1])
    assert true[1]<reflected[0]
    return dict(original=rounded(pi),reflected=rounded(twin))


def prime_orientation():
    delta=Q(0)
    seen,blind,beyond=0,0,0
    primes=[p for p in range(3,400) if all(p%i for i in range(2,int(p**.5)+1))]
    example=None
    for n in range(1,61):
        original=sum(Q(a,8*(n-1)+e+1) for a,e in zip(TRUE,EXPONENTS))
        reflected=sum(Q(a,8*(n-1)+e+1) for a,e in zip(REFLECTED,EXPONENTS))
        delta=16*delta+reflected-original
        assert reflected-original==Q(1,2*n-1)+Q(1,4*n-1)
        for p in primes:
            if p>4*n-1:
                assert delta.denominator%p!=0
                beyond+=1
            elif 2*n<p and p%4==1:
                assert delta.denominator%p!=0
                blind+=1
            elif 2*n<p:
                z=p*delta
                assert delta.denominator%p==0 and z.denominator%p!=0
                residue=z.numerator*pow(z.denominator,-1,p)%p
                assert residue==pow(16,n-(p+1)//4,p)
                seen+=1
                if n==17 and p==43:
                    example=residue
    assert example==35
    return dict(clock17_residue_at43=example,detected=seen,blind_middle_band=blind,
                blind_high_band=beyond)


def run():
    ranks=[rank(hankel(w,8)) for w in product((-1,1),repeat=4)]
    assert ranks==[8]*16
    assert rank(hankel(TRUE,8))==rank(hankel(REFLECTED,8))==4
    comparisons=0
    for n in (4,8,12):
        original,mirror=hankel(TRUE,n),hankel(REFLECTED,n)
        for i,j in product(range(n),repeat=2):
            assert mirror[i][j]==(-1)**(i+j)*original[i][j]
            comparisons+=1
    scales=[]
    for h in (8,32,128,512,2048):
        left,right=enclosed_mass(TRUE,h), enclosed_mass(REFLECTED,h)
        t=Q(h,h+1)
        a,b=ratio(enclosed_mass(TRUE,h,t),left),ratio(enclosed_mass(REFLECTED,h,t),right)
        tv_event=(a[0]-b[1],a[1]-b[0])
        scales.append(dict(clock=h//8,normalized_mass_ratio=rounded(tuple((h+1)*v for v in ratio(left,right))),
                           cutoff_probability_difference=rounded(tv_event)))
        assert 0<tv_event[0]<tv_event[1]<1
    assert scales[-1]["cutoff_probability_difference"][0]>3_670_000_000
    return dict(unit_sign_assignments=len(ranks),unit_hankel_ranks=sorted(set(ranks)),
                original_and_reflected_rank=4,reflected_hankel_entries=comparisons,
                modular_quads=root_tests(),real_interval_scale=10**10,
                independent_completed_values=endpoints(),prime_orientation=prime_orientation(),zoom=scales)


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
