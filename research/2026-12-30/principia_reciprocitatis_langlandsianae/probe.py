"""Exact compact RL receipt; --full emits full native/flat carry and charge nodes."""
import argparse, hashlib, json, sys
from dataclasses import asdict, fields, is_dataclass
from fractions import Fraction as F
from math import floor
from collections import Counter

from observational_succ.talisman_langlands import *
from observational_succ.duck_bbp import source_tail_budget, tail_interval
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_chronological import verify_tower
from observational_succ.talisman_origin_rigidity import raw_word, Word, flat_source, choose_sparse_origin
from observational_succ.talisman_congruence_exhaustion import collision_counts, native_fiber, lock_entry
from observational_succ.talisman_overlap import certified_bank, Port

def encode(x):
    if isinstance(x,F):return ("F",hex(x.numerator),hex(x.denominator))
    if is_dataclass(x):return (type(x).__name__,tuple((f.name,encode(getattr(x,f.name))) for f in fields(x)))
    if type(x) is int:return ("Z",hex(x))
    if isinstance(x,(tuple,list)):return tuple(map(encode,x))
    if isinstance(x,dict):return {k:encode(v) for k,v in x.items()}
    if type(x) in (bool,str) or x is None:return x
    raise TypeError(type(x))

def digest(rows,full=False,kind=""):
    h=hashlib.sha256()
    for v in rows:
        s=json.dumps(encode(v),sort_keys=True,separators=(",",":")).encode()
        h.update(len(s).to_bytes(8,"big"));h.update(s)
        if full:print(json.dumps([kind,encode(v)],separators=(",",":")))
    return h.hexdigest()

def march(T,B,M):
    w=raw_word(B,T[B].D,T[B].scaled,M);out=[w]
    for t in T[B+1:2*B]:
        c,r=divmod(16*t.ratio*w.remainder+M*t.increment,t.D)
        q=16*w.quotient+c
        w=Word(t.n,t.D,t.scaled,M,q,r,q%M);out.append(w)
        if t.n%127==0:assert w==raw_word(t.n,t.D,t.scaled,M)
    return tuple(out)

def native_completed(T,B,W):
    t=T[2*B+8];lo,hi=tail_interval(t.n,8)
    a=floor(F(t.scaled,t.D)+lo);b=floor(F(t.scaled,t.D)+hi)
    if a!=b:
        lo,hi=tail_interval(t.n,40)
        a=floor(F(t.scaled,t.D)+lo);b=floor(F(t.scaled,t.D)+hi)
    assert a==b
    # One certified deep floor suffices for all smaller dyadic apertures.
    d=W[0].M.bit_length()-1
    return tuple(a>>(4*(t.n-w.clock)-d) for w in W)

def audit(B,L,M,W,C,full,kind):
    assert len(W)==B==len(C);assert all(c-w.quotient in (0,1) for w,c in zip(W,C))
    H=(M.bit_length()-1)//4
    raw=collision_counts(W,L,H)
    a=prefix_budget([w.residue for w in W],L,M,2,F(1,2))
    b=prefix_budget([c%M for c in C],L,M,2,F(1,2))
    assert a['energy']==raw['charge']
    cmp=F(M,B*L)*sum(sum(v*v for v in Counter(c%M for c in C[i:i+L]).values()) for i in range(0,B,L))
    assert b['energy']==cmp and a['energy']<=2*cmp and cmp<=2*a['energy']
    for i in sorted({0,1,B//3,B//2,B-1}):
        for j in range(M.bit_length()):
            q,r,s,p,seam=coarsen_word(W[i],j,C[i])
            assert (q,r)==divmod((1<<j)*W[i].scaled,W[i].D)
    def rep(x):
        return dict(energy=str(x['energy']),increments=[str(r[2]) for r in x['rows']],
                    bad_budget=str(x['bad_budget']),maxrel_square_sum=str(x['maxrel_square_sum']),
                    bound=str(x['bound']),node_digest=digest(x['nodes'],full,kind+"_nodes"),
                    level_digest=digest(x['rows'],full,kind+"_levels"))
    return dict(raw=rep(a),completed=rep(b),long_charge=str(raw['long_charge']),
                seams=sum(c!=w.quotient for w,c in zip(W,C)),
                pair_digest=digest(raw['pairs'],full,kind+"_pairs"),
                carry_digest=digest(zip(W,C),full,kind+"_carry"))

def one(T,m,controls,full):
    B,L,K=epoch(m);M=word_aperture(K);W=march(T,B,M);C=native_completed(T,B,W)
    out=dict(B=B,L=L,M=M,H=(M.bit_length()-1)//4,native=audit(B,L,M,W,C,full,"native"))
    if controls:
        bank=certified_bank(4*B)
        D,E,S,P,Q=native_fiber(T,B,K,L,bank)
        shift,k,err,cap,lock=lock_entry(T,B,S,M)
        assert (D*shift)%E==0 and shift%1
        assert all(w.residue==M-1 for w in lock)
        out['lock']=audit(B,L,M,lock,[w.quotient+1 for w in lock],full,"lock")
        out['fiber_digest']=digest([(D,E,S,P,Q,bank,shift,k,err,cap)],full,"fiber")
        clocks=[]
        for p in bank[:8]:
            for d in (1,2,L-1,Port.make(p).order):
                row=return_clock(p,d);assert row[2]==Port.make(p).order
                clocks.append(row)
        out['clock_checks']=len(clocks)
        out['clock_digest']=digest(clocks,full,"kummer")
    print("native epoch",B,"long",out['native']['long_charge'],file=sys.stderr,flush=True)
    return out

def flat_probe(T,m,full):
    B,L,K=epoch(m);M=word_aperture(K);s=128
    seed=choose_sparse_origin(T,s)
    target=ChargedOrigin(seed.prefix_depth,seed.prefix,4,True)
    _,steps=flat_source(T,s,2*B-1,target,check=False)
    assert all(st.D==T[st.n].D and st.modified_force>0 for st in steps)
    assert any(st.correction for st in steps)
    W=tuple(raw_word(st.n,st.D,st.scaled,M) for st in steps[B-1:2*B-1])
    C=tuple(floor(M*16**w.clock*target.interval(w.clock+(M.bit_length()-1)//4)[0]) for w in W)
    assert all(c%M==target.word(w.clock,M) for w,c in zip(W,C))
    row=audit(B,L,M,W,C,full,"flat")
    row.update(B=B,L=L,M=M,prefix=seed.prefix_depth,nonzero=sum(bool(st.correction) for st in steps),
               correction_digest=digest(steps,full,"flat_corrections"),
               target_digest=digest([(target.prefix_depth,target.prefix)],full,"flat_target"))
    return row

def toy(full):
    for n in range(1,1025):assert character_coefficient(n)==coefficient(n)
    lane_rows=[]
    for N,s,t in ((7,1,F(3,5)),(11,3,F(1,3)),(13,0,F(2,3)),(19,2,F(1))):
        a=weighted_lanes(N,s,t);assert a==direct_lanes(N,s,t);lane_rows.append((N,s,t,a))
    codes=[]
    for d in (4,8):
        cols,S,P=stage_parameters(d,4)
        W=tuple(stage_word(d,4,i) for i in range(P))
        assert moment_errors(W,d,4)==(F(0),)*4
        codes.append(dict(d=d,S=S,period=P,distinct=len(set(W)),moments=["0"]*4,
                          digest=digest(W,full,"code_period")))
    bounds=[]
    for d in (24,32,48):
        cols,S,P=stage_parameters(d,4)
        # No giant period enumeration; rank proof checked directly.
        for j in range(1,5):
            for c in combinations(cols,j):
                z=0
                for x in c:z^=x
                assert z
        bounds.append(dict(d=d,S=S,period=P,completed_charge_lower=str(F(1<<d,P)),
                           column_digest=digest(cols,full,"columns")))
    return dict(lane_checks=len(lane_rows),lane_digest=digest(lane_rows,full,"weighted_lanes"),
                codes=codes,symbolic_period_bounds=bounds)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--scales",nargs="+",type=int,default=[9,11,14])
    p.add_argument("--flat-scale",type=int,default=9)
    p.add_argument("--full",action="store_true")
    args=p.parse_args();mx=max(args.scales+[args.flat_scale])
    T=conductor_tower(2*2**mx+10);assert verify_tower(T)
    print("verified tower",len(T),file=sys.stderr,flush=True)
    results=dict(scales=[one(T,m,m<=11,args.full) for m in args.scales],
                 flat=flat_probe(T,args.flat_scale,args.full),toy=toy(args.full),
                 source_digest=digest(T,args.full,"native_tower"))
    print(json.dumps(results,sort_keys=True,indent=2),file=sys.stderr if args.full else sys.stdout)
if __name__=="__main__":main()
