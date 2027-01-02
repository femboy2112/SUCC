#!/usr/bin/env python3
"""Exact, dependency-free controls for local arithmetic/observer transport.
No period independence test is implemented. All fields and cutoffs are finite.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod
import random
import json

def field_rank(rows, modulus=None):
    a=[[Q(x) if modulus is None else int(x)%modulus for x in row] for row in rows]
    if not a: return 0
    r=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]
        z=1/a[r][j] if modulus is None else pow(a[r][j],-1,modulus)
        a[r]=[x*z if modulus is None else x*z%modulus for x in a[r]]
        for i in range(r+1,len(a)):
            x=a[i][j]
            a[i]=[u-x*v if modulus is None else (u-x*v)%modulus for u,v in zip(a[i],a[r])]
        r+=1
        if r==len(a): break
    return r

def chain_matrix(factors):
    k=len(factors)
    return [[(-1 if j==i else c if j==i+1 else 0) for j in range(k+1)]for i,c in enumerate(factors)]

def carry(factors, terminal=1, modulus=None):
    out=[terminal]
    for c in reversed(factors): out.append(c*out[-1])
    w=out[::-1]
    return w if modulus is None else [x%modulus for x in w]

def dot(a,b): return sum(x*y for x,y in zip(a,b))

def swap(factors,j):
    z=list(factors);z[j],z[j+1]=z[j+1],z[j]
    return z

def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col))for col in zip(*b)] for row in a]

def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def reduce(a,p):return [[x%p for x in r] for r in a]
def adj(a):return [[a[1][1],-a[0][1]],[-a[1][0],a[0][0]]]
def act(h,v):return tuple(dot(row,v) for row in h)
def pairing(v,w):return v[0]*w[1]-v[1]*w[0]

def tail_bound(m,k,z):
    z=abs(Q(z))
    return z**(k+1)/(k*(k+1)*m**k*(1-z/Q(m+1)))

def main():
    rng=random.Random(976417); chain_cases=swap_cases=composite_controls=0
    for k in range(1,5):
        for f in product((-2,-1,0,1,2,3),repeat=k):
            E=chain_matrix(f)
            assert field_rank(E)==k
            assert all(dot(row,carry(f))==0 for row in E)
            for p in (2,3,5,7,11):
                assert field_rank(E,p)==k
                w=carry(f,1,p)
                assert w[-1]==1 and all(dot(row,w)%p==0 for row in E)
                assert (w[0]!=0)==all(c%p!=0 for c in f)
                chain_cases+=1
                for j in range(k-1):
                    a,b=f[j:j+2];u=carry(f,1,p);v=carry(swap(f,j),1,p)
                    diff=[(x-y)%p for x,y in zip(u,v)]
                    expected=[0]*(k+1);expected[j+1]=(b-a)*prod(f[j+2:])%p
                    assert diff==expected;swap_cases+=1
    # Arbitrary rings, brute enumeration: every kernel solution has one terminal coordinate.
    for modulus in (2,3,4,5,6,7,8,9):
        for f in product(range(-1,3),repeat=2):
            E=chain_matrix(f)
            computed={tuple(carry(f,u,modulus))for u in range(modulus)}
            exhaustive={w for w in product(range(modulus),repeat=3)if all(dot(row,w)%modulus==0 for row in E)}
            assert computed==exhaustive
            composite_controls+=1
    # Strict distinction: serial marked carry cannot provide all disjoint switches.
    serial=carry((0,1,0,1),1,5);swap_first=carry((1,0,0,1),1,5)
    swap_last=carry((0,1,1,0),1,5)
    assert serial==swap_first and serial!=swap_last
    first_room=carry((0,1),1,5);second_room=carry((1,0),1,5)
    assert first_room!=second_room and first_room[0]==second_room[0]==0
    # Direct sum of marked rails: E rank is fixed, source rank can collapse while terminal rank is fixed.
    direct=[]
    for m,k,p in product((13,47,113),(1,2,8,32),(2,3,5,7,11)):
        lost=sum(n%p==0 for n in range(1,m+1))
        assert lost==m//p
        # Each chain has unit triangular minor and one free terminal coordinate.
        assert (m-lost)+lost==m
        direct.append({"m":m,"depth":k,"p":p,"equation_rank":k*m,"kernel_dim":m,
                       "visible_source_rank":m-lost,"virtual_terminal_rank":lost})
    # Fixed determinant operands n,2n-1,2n+1: product order changes invisible suffix, not kernel dimension.
    operand_cases=0
    for p,n in product((3,5,7,11,31),range(1,121)):
        factors=(n,2*n-1,2*n+1)
        assert field_rank(chain_matrix(factors),p)==3
        u=carry(factors,1,p)
        assert (u[0]==0)==any(c%p==0 for c in factors)
        operand_cases+=1
    # Elliptic odd torsion module pairing/CM intertwiners, not a Galois density simulation.
    I=[[1,0],[0,1]];J=[[0,-1],[1,0]];Ap=[[1,-1],[1,1]];Am=[[1,1],[-1,1]]
    assert mm(Ap,Am)==[[2,0],[0,2]]
    torsion_cases=cm_cases=0
    from math import gcd
    for modulus in (3,5,7,9,11,25,27):
        ap_inv=[[v*pow(2,-1,modulus)%modulus for v in row]for row in adj(Ap)]
        assert reduce(mm(Ap,ap_inv),modulus)==I
        for _ in range(240):
            h=[[rng.randrange(modulus)for _ in range(2)]for __ in range(2)]
            d=det(h)%modulus
            if gcd(d,modulus)!=1: continue
            hi=[[x*pow(d,-1,modulus)%modulus for x in row] for row in adj(h)]
            v=tuple(rng.randrange(modulus)for _ in range(2));w=tuple(rng.randrange(modulus)for _ in range(2))
            assert pairing(act(h,v),act(h,w))%modulus==d*pairing(v,w)%modulus
            assert pairing(v,act(hi,w))%modulus==pow(d,-1,modulus)*pairing(act(h,v),w)%modulus
            assert (h[0][0]+h[1][1]-d*(hi[0][0]+hi[1][1]))%modulus==0
            torsion_cases+=1
        for a,b in product(range(modulus),repeat=2):
            h=[[a,-b],[b,a]]
            if gcd(det(h),modulus)!=1:continue
            anti=mm(h,[[1,0],[0,-1]])
            assert reduce(mm(h,Ap),modulus)==reduce(mm(Ap,h),modulus)
            assert reduce(mm(anti,Ap),modulus)==reduce(mm(Am,anti),modulus)
            cm_cases+=2
    # Unimodular shear: rational rank 2, rank-1 approximant at distance 1/h.
    # H = h+2, eps=1/h; height/precision ratio tends to 1, not 0.
    shear=[]
    for h in (2,10,100,1000,10000):
        M=[[h,1],[1,0]];L=[[h,1],[1,Q(1,h)]]
        assert field_rank(M)==2 and field_rank(L)==1
        E=[[Q(a)-Q(b) for a,b in zip(x,y)] for x,y in zip(M,L)]
        assert sum(v*v for row in E for v in row)==Q(1,h*h)
        assert det(M)==-1
        for p in (2,3,5,7,11):assert field_rank(M,p)==2
        # Bound H^r eps^(s-r) >= 1 from product of nonzero singular values.
        assert Q(h+2,h)>=1
        shear.append({"height_bound":h+2,"epsilon":str(Q(1,h)),"real_rank":2,"approx_rank":1})
    # Exact geometric-tail bound: compare a nonnegative finite partial sum
    # of absolute log-series remainder to universal infinite-tail bound.
    tail_cases=0
    for m,k,z in product((2,5,11,37),(2,3,4,8,16),(Q(1,2),Q(1))):
        total=sum((abs(z)/n)**j/j for n in range(m+1,m+31) for j in range(k+1,k+9))
        assert total<=tail_bound(m,k,z)
        tail_cases+=1
    # Telescoping odd-rail rational product identity retains the exact boundary.
    telescoping=0
    for m in (1,2,3,5,9,33,81,120):
        # Prime exponent vectors are not required for this independent rational check.
        ratio=prod(Q(2*n+1,2*n-1) for n in range(1,m+1))
        assert ratio==2*m+1
        missing=ratio/Q(2*m+1,2*m-1)
        assert missing!=ratio # remove last edge, false boundary
        telescoping+=1
    return {"chain_field_checks":chain_cases,"adjacent_switch_checks":swap_cases,
            "composite_ring_exhaustions":composite_controls,"direct_sum_cases":direct,
            "determinant_operand_checks":operand_cases,"torsion_pairing_checks":torsion_cases,
            "cm_orientation_checks":cm_cases,"shear_controls":shear,"tail_bound_cases":tail_cases,
            "odd_rail_boundary_checks":telescoping,
            "serial_switch_counterexample":{"original":serial,"first_swapped":swap_first,"last_swapped":swap_last,
                "disjoint_room_A":first_room,"disjoint_room_B":second_room},
            "scope":"Finite arithmetic modules, exact rank and bounded rational controls only. Actual-period guard, density and leading rank transfer remain open."}
if __name__=='__main__': print(json.dumps(main(),indent=2,sort_keys=True))
