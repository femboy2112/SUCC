"""Certified compact every-tick lag test. No pi digit file or floating phase input."""
from fractions import Fraction as F
from math import gcd
import json
import numpy as np

B_BANK = (256, 1024, 4096, 16384, 32768)
L_BANK = (16, 64, 256)
K = 40
M = 1 << K
b = 16
C = 255
N = 2*max(B_BANK)+2*max(L_BANK)+24
# x=pi/16; integer lower bound from each signed four-pole row.
# A floor of a signed term differs from it by [0,1), so total error <=4N.
# Scale=16^(N+4). The positive remaining tail is <16^-N/15
# (r(N+1)<1), contributing at most 16^4/15 to this scale.
lo=0
for n in range(1,N+1):
    shift=4*(N+4-n)
    lo += (4<<shift)//(8*n-7) + (-2<<shift)//(8*n-4) + (-1<<shift)//(8*n-3) + (-1<<shift)//(8*n-2)
err=4*N+(16**4+14)//15
# Completed earlier port is (16^2-1)16^(n-1) x mod 1.
# Whole interval at 40-bit scale is certified to width < one grid unit.
Clo=C*lo
assert C*err < 1 << (4*(N+4-(2*max(B_BANK)+2*max(L_BANK)-1))-K)

def grid(n):
    s=4*(N+4-(n-1))-K
    a=Clo>>s
    z=(Clo+C*err)>>s
    assert z-a<=1
    return a&(M-1)

# Genuine raw return/16 differs from this grid on the circle by at most
# 2/M + 2/(16 n^3), using the positive difference of BBP tails.
# The tent is b^2-Lipschitz; a pair costs at most twice this error.
y=np.array([grid(n) for n in range(2*max(B_BANK)+2*max(L_BANK)+1)], dtype=np.int64)

def tent(t):
    x=np.abs(t)
    x=np.minimum(x,M-x)
    return b*np.maximum(M-b*x,0)

rows=[]
for B in B_BANK:
    for L in L_BANK:
        # numerator exact in grid units: sum over starts and ordered window pairs
        num=B*L*b*M
        for k in range(1,L):
            z=tent(y[B+2*k:2*B+2*(L-1)]-y[B:2*B+2*(L-1-k)])
            ps=np.concatenate(([0],np.cumsum(z,dtype=np.int64)))
            assert int(ps[-1])>=0
            num += 2*sum(int(ps[2*j+B]-ps[2*j]) for j in range(L-k))
        den=B*L*L*M
        v=F(num,den)
        bound=2*b*b*(F(2,M)+F(2,16*B**3))
        low=max(F(1),v-bound);high=v+bound
        assert high>=low
        rows.append(dict(B=B,L=L,grid_energy=str(v),lower=str(low),upper=str(high),lower_floor_9=int(low*10**9),upper_ceil_9=-int((-high*10**9)//1),diagonal=str(F(b,L))))

# Independent literal Fraction recurrence, no high-precision digit engine.
U=[F(0)]
for n in range(1,100):
    r=F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
    U.append(16*U[-1]+r)

def circ(x):
    return x-x//1

def dist(x):
    a=circ(x);return min(a,1-a)

def tentF(x):
    return b*max(0,1-b*dist(x))

small=[];sweep_checks=0;grid_checks=0
for n in range(1,90):
    v=circ((U[n+2]-U[n])/16)
    assert dist(v-F(grid(n),M))<=F(2,M)+F(2,16*n**3)
    grid_checks+=1

def sweep(xs):
    ev={F(0):0,F(1):0}
    def put(a,d):ev[a]=ev.get(a,0)+d
    def interval(a,c):
        if a<c:put(a,1);put(c,-1)
    for x in xs:
        a=circ(x-F(1,b))
        if a<=x:interval(a,x)
        else:interval(a,F(1));interval(F(0),x)
    last=F(0);c=0;s=F(0)
    for x in sorted(ev):
        s+=(x-last)*c*c;c+=ev[x];last=x
    assert c==0
    return b*b*s/len(xs)**2
for B in (17,37):
    for L in (2,4,8):
        exact=F(0)
        for n in range(B,2*B):
            xs=[circ((U[n+2*j+2]-U[n+2*j])/16) for j in range(L)]
            val=sum((tentF(a-c) for a in xs for c in xs),F(0))/L**2
            assert val==sweep(xs)
            exact+=val;sweep_checks+=1
        exact/=B
        gnum=B*L*b*M
        for k in range(1,L):
            zz=tent(y[B+2*k:2*B+2*(L-1)]-y[B:2*B+2*(L-1-k)])
            ps=np.concatenate(([0],np.cumsum(zz,dtype=np.int64)))
            gnum+=2*sum(int(ps[2*j+B]-ps[2*j]) for j in range(L-k))
        gval=F(gnum,B*L*L*M)
        bound=2*b*b*(F(2,M)+F(2,16*B**3))
        assert abs(exact-gval)<=bound
        small.append(dict(B=B,L=L,grid=str(gval),exact_floor_9=int(exact*10**9)))
# Uniform grid, lock, uniform one-digit marginal but deterministic periodic word.
assert sweep([F(j,16) for j in range(16)])==1
assert sweep([F(0)]*16)==16
period=int('0123456789abcdef',16);den=16**16-1
periodic=[F((period*16**j)%den,den) for j in range(16)]
assert sorted(int(x*16) for x in periodic)==list(range(16))
assert sweep(periodic)>1
out=dict(source_terms=N,grid_bits=K,source_rounding_bound=err,grid_checks=grid_checks,sweep_checks=sweep_checks,small=small,rows=rows,periodic_control=str(sweep(periodic)))
print(json.dumps(out,indent=2))
