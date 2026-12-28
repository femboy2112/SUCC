"""Fresh deterministic holdouts. --full emits the full carried occurrence data."""
import argparse
from dataclasses import asdict
from fractions import Fraction as F
import hashlib, json, sys
from random import Random
from observational_succ.talisman_coherence import (
    Family, recognize, refine_recognition, split, exact_origin, native_families,
    native_predictions, cyclic_words, debruijn, affine_balance,
)
from observational_succ.talisman_tensor import Report, source_states
from observational_succ.talisman_overlap import Overlap, certified_bank, aperture
from observational_succ.talisman_history import history, seam_control
from observational_succ.talisman_memory import (
    chronology_key, chronology_labels, completed_words, seam_threshold,
)
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_existential import origin_ledger
from observational_succ.talisman_logarithm import log_ward, log_transport, native_stride

if hasattr(sys,"set_int_max_str_digits"): sys.set_int_max_str_digits(0)

def digest(x):
    return hashlib.sha256(json.dumps(x,default=str,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def compact(p):
    return (p.statistical,p.structural,p.unresolved,p.capacity)

def native(X,full):
    o=Overlap.replay(certified_bank(X)); d=2
    z=exact_origin(o); original=source_states(o); assert z==original[0]
    lock=literal_force_lock(o,16**d,X//8); seam,idx=seam_control(o)
    ports=chronology_key(o)
    S=tuple(chronology_labels(ports,n) for n in range(o.start,o.end+1))
    decode=dict(zip(S,range(o.start,o.end+1)))
    assert len(decode)==o.N
    # All anchor candidates have the same primary bank residue. Some
    # differ in complementary and winding state. Counts may be enormous.
    broad=Family(z-o.L*o.Q,o.Q,2*o.L+1)
    assert broad.contains(z)
    br,journal=native_families(o,broad)
    sample=tuple(sorted({0,o.N//2,o.N-1}))
    broad_rows=[]
    for i in sample:
        for j in range(d):
            r=recognize(br[i],o.D,j)
            actual=original[i]
            assert br[i].contains(actual)
            paid=refine_recognition(r,Report(actual,actual,0,1))
            assert paid.recognized==16**(j+1)*actual//o.D%16
            broad_rows.append((i,j,r,paid))
    cases={}
    for name,vals in (("literal",original),("wrong_origin",lock.scaled),("seam",seam)):
        rows,arrows=native_families(o,Family(vals[0],o.Q,1))
        assert tuple(r.first for r in rows)==vals
        pred=native_predictions(o,rows,d); hist=history(o,d,scaled=vals)
        done=completed_words(o,d,scaled=tuple(r.first for r in rows))
        threshold=tuple(seam_threshold(a,b,d,c) for a,b,c in zip(done.raw,done.completed,done.carry))
        # Decode completed words independently from the certified common endpoint
        # by inverse clock lookup. No observed child is an input to S.
        coded=tuple((done.integer >> (4*(done.end-decode[s]-d)))%16**d for s in S)
        assert coded==done.completed
        rawsplits=[]; compsplits=[]; partial=[]; wds=[]; ts=[]
        V=tuple(o.ports[0].label(n) for n in range(o.start,o.end+1))
        for j in range(d):
            W=hist.words[j]; E=tuple(b-16*a for a,b in zip(W,hist.words[j+1]))
            assert tuple(r[0][j].recognized for r in pred)==E
            p=split(W,E,S); assert p.unresolved==0
            w=log_ward(hist,j,V); assert p.statistical==w.pressure
            p1=split(W,E,V); assert p1.structural==w.accessible
            wc=tuple(x//16**(d-j) for x in done.completed)
            ec=tuple(x//16**(d-j-1)%16 for x in done.completed)
            pc=split(wc,ec,S); assert pc.unresolved==0
            rawsplits.append(p); compsplits.append(pc); partial.append(p1)
            wds.append(w);ts.append(log_transport(o,hist,j,scaled=vals))
        entry=origin_ledger(o,vals)
        assert not any(entry[1][1:]) and bool(entry[1][0])==(name!="literal")
        edges=tuple(native_stride(o,n,h,scaled=vals) for h in (1,3) for n in (o.start,o.end-h))
        raw={"input_entry":vals[0],"anchor_family":rows,"signed_arrows":arrows,
             "native_predictions":pred,"history":hist,"completion":done,"threshold":threshold,
             "ports":o.ports,"locator_labels":S,"entry_ledger":entry,"log_ward":wds,
             "interior_terminal_transport":ts,"native_stride":edges,
             "raw_splits":rawsplits,"completed_splits":compsplits,"partial_splits":partial}
        # Dataclasses are fieldwise expanded, not opaque repr strings.
        def unpack(v):
            if hasattr(v,"__dataclass_fields__"): return unpack(asdict(v))
            if isinstance(v,dict): return {k:unpack(x) for k,x in v.items()}
            if isinstance(v,(list,tuple)): return [unpack(x) for x in v]
            return v
        raw=unpack(raw)
        cases[name]={"origin_nonzero":bool(entry[1][0]),"raw_split":list(map(compact,rawsplits)),
                    "completed_split":list(map(compact,compsplits)),
                    "partial_split":list(map(compact,partial)),
                    "seam_count":len(hist.seam_starts),"completion_changes":sum(bool(t) for t in threshold),
                    "raw_sha256":digest(raw)}
        if full:cases[name]["raw"]=raw
    assert cases["seam"]["seam_count"]>0
    out={"X":X,"N":o.N,"bank_size":len(o.ports),"prescribed_aperture":aperture(X),
         "depth":d,"locator_ports":[p.p for p in ports],"locator_cardinality":len(decode),
         "family_candidate_count":broad.count,"broad_recognition":
         [(i,j,r.recognized,p.recognized,sum(r.counts)) for i,j,r,p in broad_rows],
         "broad_sha256":digest([list(map(asdict,br)),list(map(asdict,journal)),
                               [(i,j,asdict(r),asdict(p)) for i,j,r,p in broad_rows]]),
         "cases":cases}
    if full:out["broad_raw"]=[list(map(asdict,br)),list(map(asdict,journal)),
                               [(i,j,asdict(r),asdict(p)) for i,j,r,p in broad_rows]]
    return out

def main():
    a=argparse.ArgumentParser();a.add_argument("--full",action="store_true");args=a.parse_args()
    rng=Random(510695); hold=[]
    for _ in range(300):
        D=rng.randrange(2,251); d=rng.randrange(9); B=rng.randrange(2,21)
        f=Family(rng.randrange(-700,701),rng.randrange(1,200),rng.randrange(1,100))
        r=recognize(f,D,d,B)
        brute=[(B**(d+1)*(f.first+k*f.step)//D)%B for k in range(f.count)]
        assert r.counts==tuple(brute.count(i) for i in range(B))
        hold.append(asdict(r))
    # Huge symbolic family: no enumeration, one recognized query despite
    # retained unbounded-in-the-control winding multiplicity.
    huge=recognize(Family(-999,1000,10**100),1000,0)
    assert huge.recognized==0 and huge.counts[0]==10**100
    balances=[]
    for _ in range(100):
        D=rng.randrange(2,300); d=rng.randrange(6); B=rng.randrange(2,12)
        f=Family(rng.randrange(-500,501),rng.randrange(1,170),rng.randrange(1,500))
        b=affine_balance(f,D,d,B)
        assert b.family_pressure<=b.pressure_bound
        balances.append(asdict(b))
    cycles=[]
    for B,r in ((2,7),(4,4),(16,2)):
        words=cyclic_words(debruijn(B,r),r+3,B)
        values=[]
        for j in range(r+3):
            p=split((w[:j] for w in words),(w[j] for w in words),range(len(words)),B)
            assert p.statistical==(0 if j<r else p.capacity) and p.unresolved==0
            values.append(compact(p))
        cycles.append({"radix":B,"order":r,"count":len(words),"split":values,
                       "word_sha256":digest(words),**({"words":words} if args.full else {})})
    result={"recognition_holdouts":len(hold),"recognition_digest":digest(hold),"balance_holdouts":len(balances),"balance_digest":digest(balances),
            "huge":asdict(huge),"periodic_controls":cycles,
            "native":[native(X,args.full) for X in (1696,2496,3296)]}
    if args.full:result["recognition_raw"]=hold;result["balance_raw"]=balances
    print(json.dumps(result,sort_keys=True,indent=2,default=str))

if __name__=="__main__":main()
