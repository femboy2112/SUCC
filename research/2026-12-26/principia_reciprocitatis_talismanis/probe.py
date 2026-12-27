"""Reproducible independent exact checks, fixed seeds and adversarial controls."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
from itertools import product
import json
import random
import reciprocal as R

def run():
    rng=random.Random(0x1113C24)
    fields={}
    for f in (R.F11,R.F13):
        i,w,z,u=R.clocks(f)
        # Check field property independently via multiplication table of each nonzero.
        for a in f.elements():
            if a==(0,0):continue
            assert len({f.mul(a,b) for b in f.elements()})==f.p**2
        table=[]
        for k in range(24):
            v=f.pow(u,k)
            assert f.pow(v,f.p)==f.conj(v)
            assert R.reduction(R.DT.zeta(k),f.p)==v
            assert R.galois(R.galois(R.DT.zeta(k),13),11)==R.DT.zeta(-k)
            table.append((k,v,f.conj(v)))
        fields[str(f.p)]=dict(i=i,omega=w,z12=z,z24=u,table=table)
    groups={}
    for p in (11,13,143):
        g=R.group(p)
        digest=sha256(json.dumps(sorted(g),separators=(",",":")).encode()).hexdigest()
        groups[str(p)]=dict(size=len(g),slopes=len({h for h,c in g}),translations=len({c for h,c in g if h==1}),digest=digest)
    orbit=R.joint_frequency_orbits()
    mixed=[dict(size=len(o),seed=o[0],sign=R.legendre_pair(*o[0]) if len(o)==60 else None) for o in orbit]
    assert sorted(len(o) for o in orbit)==[1,10,12,60,60]
    row=R.source();digest=sha256();affine=0;actual=0
    for j in range(384):
        x=(2*rng.randrange(1,2**28)+1)*(-1 if j%2 else 1)
        w,states=R.DT.signed_trace(x,rng.randrange(1,14));m=R.GT.mark(w)
        assert m.on(x)==states[-1]
        addr=R.GT.address(m);q,z=divmod((x-1)//2-addr["U"],m.P);assert z==0
        e=R.DT.event(w,q);assert e.states==states
        rec=R.phase_record(m)
        assert R.CA.lift(w).char()==-rec["L"]%24
        for p in (11,13,143):
            h,c=R.aff(m,p);assert (h*x+c)%p==states[-1]%p;affine+=1
        if j<48:
            v=R.ports(w,q,row);assert v["C"]==m.C and v["x"]==x
            R.gamma(w,q,Q(j%7-3,2),Q(1,3));actual+=1
        state=tuple(sorted((rng.randrange(26),rng.randrange(1,5)) for _ in range(rng.randrange(4))))
        if j<128:
            R.oscillator_intertwiner(m,state,j%7-3,(1,11,13,23)[j%4])
        digest.update(json.dumps([x,w,states,m.C,e.L,e.E],separators=(",",":")).encode()+b"\n")
    # Independent exact arithmetic on every pair of 24 phases.
    products=0
    for p in (11,13):
        f={11:R.F11,13:R.F13}[p]
        for a,b in product(range(24),repeat=2):
            z=R.DT.mul24(R.DT.zeta(a),R.DT.zeta(b))
            assert R.reduction(z,p)==f.mul(R.reduction(R.DT.zeta(a),p),R.reduction(R.DT.zeta(b),p))
            products+=1
    t=R.FR.block_tape(17);h=R.holonomy(t)
    even,odd=R.FR.limit_bracket(t,16),R.FR.limit_bracket(t,17)
    assert max(even[0],odd[0]-Q(1,4))<=min(even[1],odd[1]-Q(1,4))
    a,b,m,n=R.root_alias()
    a1,b1=(8,128),(128,8)
    m1,n1=R.GT.mark(a1),R.GT.mark(b1)
    assert R.CA.lift(a1)==R.CA.lift(b1) and R.aff(m1,143)==R.aff(n1,143) and m1.C!=n1.C
    oddrow=R.odd_source(2,2)
    pure=[R.odd_decode(x,10223,2,2,oddrow) for x in (-10223,-1,0,1,10223)]
    return dict(fields=fields,groups=groups,mixed_frequency_orbits=mixed,
       signed_seed_holdouts=384,affine_replays=affine,source_gamma_ports=actual,
       oscillator_holdouts=128,cyclotomic_products=products,history_digest=digest.hexdigest(),
       source_clock=row[0],source_conductor=str(row[2]),odd_source_clock=oddrow[0],
       odd_boundary=pure,birth_contacts={str(p):[R.birth(p,r) for r in range(1,4)] for p in (11,13)},
       fibonacci_commutators=[(k,str(v)) for k,v in h],
       root_alias=dict(n=m.n,V=m.V,carries=[m.C,n.C],fixed_points=["5/7","1"],projection=R.aff(m,143)),
       full_lift_alias=dict(words=[a1,b1],carries=[m1.C,n1.C],projection=R.aff(m1,143)),
       scope="exact finite arithmetic and declared oscillator lift; no physical identification or global stopping claim")
if __name__=="__main__":
    a=run();p=Path(__file__).with_name("receipt.json")
    p.write_text(json.dumps(a,indent=2)+"\n")
    print(json.dumps({k:v for k,v in a.items() if k not in ("fields","source_conductor")},indent=2))
