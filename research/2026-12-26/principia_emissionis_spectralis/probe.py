"""Deterministic exact receipt; --full retains complete unwrapped objects."""
import argparse,hashlib,json,sys
from fractions import Fraction as F
import emission as E

def enc(x):
    if isinstance(x,F):
        return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),default=enc)
def digest(x):
    return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()

def build(full=False):
    mu=E.moments(E.LANES,12)
    atoms,p=E.prony(mu,4,8)
    samples=[(8*n,E.DUCK.forcing(n+1)) for n in range(12)]
    other,num,den=E.fit_neutral(samples,4,8)
    assert atoms==other==E.LANES
    fresh=[]
    for n in range(12,36):
        y=E.DUCK.forcing(n+1);r=E.resolvent(atoms,8*n)
        assert y==r
        fresh.append((n,y))
    # All source and terminal data are retained, not inferred from a hash.
    N=96
    journal=E.prefix_journal(N)
    steps=E.actual_steps(N)
    assert sum(map(E.validate_lane,journal))==steps[-1]["raw_after"]==E.DUCK.lifted_orbit(N)
    t=E.twin_enrichment(N,32)
    comms=[]
    for a,c in E.LANES:
        v=tuple(F(c,8*n+a) for n in range(24))
        for s in (F(-3,2),F(-1),F(1,2),F(1),F(3,2),F(3)):
            for q in (E.Q,F(2,7)):
                w=E.commutator(s,q,v,a)
                assert w==E.commutator_rhs(s,q,v)
                assert E.double_commutator(s,q,v,a)==E.double_rhs(s,q,v)
                comms.append((a,s,q,w))
    emissions=[]
    for n in (1,2,3,5):
        a=E.prefix_atoms(n)
        m=E.moments(a,8*n+3)
        out,loc=E.prony(m,4*n,8*n)
        assert a==out
        emissions.append(dict(end=n,atoms=out,locator=loc,moments=m))
    tape,folded=E.marked_convolution(atoms,atoms)
    assert E.moments(folded,3)==(0,0,450)
    receipt=dict(scope="finite marked spectral emission; no selected normality",
                 moments=mu,atoms=atoms,locator=p,numerator=num,denominator=den,
                 jets=[E.jet(atoms,k) for k in range(8)],green=E.green_energy(atoms),
                 chronological_rows=N,lane_records=len(journal),twin_ports=len(t["ports"]),
                 twin_births=len(t["births"]),twin_gamma_rows=sum(len(r["rows"]) for r in t["parent_gamma"]),
                 fresh_holdouts=len(fresh),commutator_cases=len(comms),
                 reconstructed_prefix_atoms=sum(len(r["atoms"]) for r in emissions),
                 address_alias=[[0,1],[3,1]],seed_alias=F(1,3), product_moments=E.moments(folded,3),product_marks=len(tape))
    payload=dict(journal=journal,steps=steps,twin=t,fresh=fresh,
                 commutators=comms,emissions=emissions,product_tape=tape)
    for k,v in payload.items(): receipt[k+"_sha256"]=digest(v)
    if full: receipt["payload"]=payload
    return receipt
if __name__=="__main__":
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true")
    print(dump(build(p.parse_args().full)))
