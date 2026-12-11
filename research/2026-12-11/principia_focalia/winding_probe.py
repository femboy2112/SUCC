"""Audit finite masked scores, paired turn, signed crossings and quadrature.
Run in the packet directory. Integer certification and floating diagnostics are separate.
"""
import csv
from fractions import Fraction as F
from math import isqrt, lcm, pi, log, sqrt
import json
from pathlib import Path
import numpy as np
from scipy.integrate import simpson, solve_ivp

G = 1 << 56
R = G // 16
UNIT = 10**6


def direct(b, k):
    # A different grouping of terms and no deep shared anchor.
    x = F(0)
    h, label = 3, 0
    raw, snap, ids = [], [], []
    for n in range(1, 2*b):
        p = 8*n
        x = (16*x + F(4,p-7)-F(2,p-4)-F(1,p-3)-F(1,p-2)) % 1
        h = lcm(h, 2*n-1)
        if n < b:
            continue
        if n > b and all((2*n-1)%j for j in range(2, isqrt(2*n-1)+1)):
            label += 1
        ids.append(label)
        raw.append(int(G*x))
        snap.append(int(G*F(int(x*h), h)))
    def pairs(y, cut):
        scores = [0, 0]
        nearby = 0
        for i, a in enumerate(y):
            for j, v in enumerate(y):
                r = abs(a-v)
                val = 16*max(0, R-min(r, G-r)) - R
                far = abs(ids[i]-ids[j]) > cut
                scores[far] += val
                nearby += int(not far)
        return scores, nearby
    scores, n = pairs(raw, k)
    snap_scores, m = pairs(snap, k)
    assert n == m
    if b == 128:
        wrong, p = pairs(raw, k-1)
        assert p != n and abs(wrong[1]-scores[1]) > 1024*b*b
    return raw, snap, n, label+1, scores, snap_scores


def census():
    assert lcm(*range(1,128,2)) > G
    # CSV numerators have denominator R B^2. Radius (512*16/G)*B^2*R = 512 B^2.
    def bounds(z,b):
        r = 512*b*b
        return [(z-r)*UNIT//(R*b), -((-(z+r)*UNIT)//(R*b))]
    rows, positive, references = [], 0, 0
    for j, rec in enumerate(csv.DictReader(Path("focal_census.csv").read_text().splitlines()), 6):
        b,k,count,near,a,c,f,start,end = map(int, rec.values())
        assert b == 2**j and k**5 <= b < (k+1)**5
        assert a == c+f and a >= 0 and 0 < near < b*b
        if b<=512:
            raw,snap,n,blocks,r,v = direct(b,k)
            assert blocks == count and n == near
            for grid, score in [(raw,r), (snap,v)]:
                assert all(min((x-y)%G,(y-x)%G)<=17
                           for x,y in [(start,grid[0]),(end,grid[-1])])
                # Direct grids introduce one extra mesh unit.
                assert all(abs(u-w)<=544*b*b for u,w in zip(score,[c,f]))
                references += 1
        nums = [bounds(z,b) for z in [a,c,f]]
        assert nums[-1][0]*nums[-1][1] > 0
        positive += int(f > 0)
        rows.append([b,*nums])
    assert len(rows) == 15 and positive == 7
    return dict(columns=["B","B*full","B*near","B*far"], unit_denominator=UNIT,
                positive_far=positive, negative_far=len(rows)-positive, rows=rows,
                direct_grid_replays=references)


def turn(y):
    b = len(y)
    d = abs(y[:,None]-y[None,:])
    full = np.mean(16*np.maximum(0,1-16*np.minimum(d,1-d))-1)
    k = np.arange(1,64*b+1)
    k = k[k%16 != 0]
    a = 2*np.sinc(k/16.)**2
    w = a/(15*k*k)
    assert w.sum()<1
    # Evaluate via paired phase gates, then compare with the direct clock mean.
    minus, plus = (15*y)%1, (17*y)%1
    phases = np.exp(2j*pi*np.outer(k,9*minus))*np.exp(-2j*pi*np.outer(k,8*plus))
    h = np.fft.fft(phases,axis=1)/b
    assert np.max(abs(np.sum(abs(h)**2,axis=1)-1)) < 5e-12
    ak = a @ abs(np.exp(-2j*pi*np.outer(k,y)).mean(axis=1))**2
    assert abs(15*((k*k*w)@abs(h[:,0])**2)-ak)<2e-10
    assert -1e-10 <= full-ak < 1/b
    return float(full),float(ak)


def optics(ak, m):
    # Wronskian-one transfer in the s coordinate, arbitrary squeezed incoming frame.
    c = 3/16
    lo,hi = 5/16,7/16
    q = (8*pi*m)**2*ak
    omega = max(sqrt(q),1.)
    def rhs(s,v):
        w = q + c/(1+s)**2
        return [v[2],v[3],-w*v[0],-w*v[1]]
    t = np.linspace(lo,hi,8193)
    a,b,ap,bp = solve_ivp(rhs,(lo,hi),[1/sqrt(omega),0,0,sqrt(omega)],
                         method="DOP853",t_eval=t,rtol=2e-12,atol=1e-14).y
    assert max(abs(a*bp-ap*b-1)) < 1e-8
    phases = np.unwrap(np.angle(a-1j*b))
    assert np.all(np.diff(phases)<0) and max(abs(np.diff(phases)))<.1
    rotations = (phases[0]-phases[-1])/pi
    integral = simpson(1/(a*a+b*b),x=t)/pi
    assert abs(rotations-integral)<2e-8
    counts=[]
    for theta in [.37,1.52,2.69]:
        v = np.cos(theta)*a+np.sin(theta)*b
        n = int(np.count_nonzero(v[1:]*v[:-1]<0))
        assert m*sqrt(ak)-1 <= n <= m*sqrt(ak)+1+1/(16*pi)
        assert abs(n-rotations)<1+1e-8
        counts.append(n)
    # Non-isotropic mixed covariance. The angle changes, the count bound survives.
    sigma = np.array([[1.,.3],[.3,2.]])
    var = a*a+.6*a*b+2*b*b
    mixed = simpson(sqrt(np.linalg.det(sigma))/var,x=t)/pi
    assert max(abs(mixed-u) for u in counts)<1+1e-6
    return dict(counts=counts,half_turns=round(rotations,8),
                variance_readout=round(integral,8),mixed_readout=round(mixed,8))


def cap_controls():
    # ITC-1 on the subinterval 1/4 <= t <= 1/2, |x'|=1. A=1. Fix h=1.
    # Zero score gives q<0. All labels identical give 2^-1(3^(D-1)-1).
    out = []
    for d in (2, 5, 9, 10):
        w = log(2)/(d*(d+1))
        E = (3**(d-1)-1)/2
        q = E-w*w/8
        phase = sqrt(q)*.25
        low = int(np.floor(phase/pi))
        out.append([d,low])
    assert out[0][1]==0 and out[-1][1]>=2
    return out


def main():
    exact = census()
    ys = direct(64,2)[0]
    cases = {"raw64_mesh":np.array(ys)/G, "point":np.zeros(64),
             "null_grid":np.arange(64)/64}
    runs = {}
    for name,y in cases.items():
        a,ak = turn(y)
        runs[name]=dict(full=round(a,12),truncated=round(ak,12),
                        turns=[optics(ak,m) for m in (1,7,24)])
    assert runs["point"]["turns"][-1]["counts"][0]>90
    assert runs["null_grid"]["turns"][-1]["counts"][0]==0
    print(json.dumps(dict(integer_intervals=exact, floating_controls=runs,
                          cap_half_turn_floors=cap_controls()),indent=2,allow_nan=False))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("assertions required")
    main()
