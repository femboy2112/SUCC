"""Finite development checks, not a Gamma transcendence proof or archival timestamp verification."""
from fractions import Fraction as F
from math import factorial
import hashlib
import json
from pathlib import Path
import re
import mpmath as mp

def harmonic(n,d=1):
    return sum((F(1,k**d) for k in range(1,n+1)),F(0))

def mul(a,b,d):
    return [sum((a[k]*b[i-k] for k in range(i+1)),F(0))
            for i in range(d+1)]

def reciprocal(p,d):
    assert p[0]==1
    q=[F(1)]
    for i in range(1,d+1):
        q.append(-sum((p[k]*q[i-k] for k in range(1,i+1)),F(0)))
    return q

def logunit(u,d):
    # Independent formal derivative/inverse calculation, rather than summing logs.
    inv=reciprocal(u,d)
    return [F(0)]+[sum((k*u[k]*inv[i-k] for k in range(1,i+1)),F(0))/i
                    for i in range(1,d+1)]

def factors(N,m,d,delete=None):
    p=[F(1)]+[F(0)]*d
    for k in range(N+1):
        if k==m or k==delete:
            continue
        p=mul(p,[F(1),F(1,k-m)]+[F(0)]*(d-1),d)
    return p

def mf(q):
    return mp.mpf(q.numerator)/q.denominator

def main():
    root=Path(__file__).parent
    data=json.loads((root/'SOURCE_PINS.json').read_text())
    pins=data['source_records']
    ids=[r['id'] for r in data['prompt_register']['records']]
    assert ids==[f'U{i:02d}' for i in range(1,43)]
    assert len(pins)==34 and len({(p['repo'],p['commit'],p['path']) for p in pins})==34
    assert len({p['repo'] for p in pins})==4
    for p in pins:
        assert re.fullmatch('[0-9a-f]{40}',p['blob'])
        assert re.fullmatch('[0-9a-f]{40}',p['commit'])
        assert p['url']==f"https://github.com/{p['repo']}/blob/{p['commit']}/{p['path']}"
    july=[p for p in pins if 'ALETHEIA_THREE_PLACES' in p['path']]
    assert len(july)==2 and july[0]['blob']==july[1]['blob']
    print('source-map schema: 34 pins / 4 repos, 42 original-register entries, repeated July blob PASS')
    print('  This checks structural integrity only; remote source verification was a separate read.')

    count=0
    for N in (1,2,3,5,8,13,20,30):
        for m in range(N+1):
            d=8
            den=factors(N,m,d)
            unit=reciprocal(den,d)
            log=logunit(unit,d)
            for k in range(1,d+1):
                expected=(harmonic(m,k)+(-1)**k*harmonic(N-m,k))/k
                assert log[k]==expected, (N,m,k,log[k],expected)
                count+=1
            lead=F(factorial(N),N**m)
            for k in range(N+1):
                if k!=m:
                    lead/=k-m
            assert lead==F((-1)**m*factorial(N),factorial(m)*factorial(N-m)*N**m)
    print(f'finite poles and independent exact reciprocal/log: {count} jet coefficients PASS')

    for N in (4,9,16):
        for m in range(1,N):
            d=6
            orig=logunit(reciprocal(factors(N,m,d),d),d)
            mutant=logunit(reciprocal(factors(N,m,d,delete=m-1),d),d)
            assert all(orig[i]-mutant[i]==F(1,i) for i in range(1,d+1))
    print('negative-offset deletion changes every retained jet exactly PASS')

    for m in range(12):
        for n in range(12):
            for d in range(1,7):
                hm,hn=harmonic(m,d)/d,harmonic(n,d)/d
                common=F(17,29)
                shift=F(9,7)
                r=(common+hm)+(-1)**d*(common+hn)
                rp=(common+shift+hm)+(-1)**d*(common+shift+hn)
                assert r==(1+(-1)**d)*common+hm+(-1)**d*hn
                assert rp-r==(1+(-1)**d)*shift
                assert (common+hm)-(common+hn)==hm-hn
    print('reflected rows: 864 exact pairs/degrees incl shared-gauge mutation PASS')

    mp.mp.dps=55
    tests=0
    for m in (0,1,3,7):
        # Independent ordinary Gamma near 1, then actual pole recurrence moved by m.
        def log_normalized(t):
            return mp.log(mp.gamma(1+t))-sum(mp.log1p(-t/k) for k in range(1,m+1))
        coeff=mp.taylor(log_normalized,0,7)
        for d in range(1,8):
            analytic=mf(harmonic(m,d)/d)+( -mp.euler if d==1 else (-1)**d*mp.zeta(d)/d)
            assert abs(coeff[d]-analytic)<mp.mpf('1e-48')
            for N in (m+1,m+13,m+100):
                L=N-m
                finite=mf((harmonic(m,d)+(-1)**d*harmonic(L,d))/d)
                if d==1:
                    finite+=mp.log(N)
                bound=mp.mpf(m+1)/L if d==1 else mp.mpf(L)**(1-d)/(d*(d-1))
                assert abs(finite-analytic)<=bound
                tests+=1
    print(f'independent Gamma Taylor / finite tail bound: {tests} numerical comparisons PASS')
    print('5 groups PASS; analytic proof and source-field relation claims remain paper-level.')

if __name__=='__main__':
    main()
