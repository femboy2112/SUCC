"""Exact receipt; --full emits the complete raw native and operational ledgers."""
import argparse
from dataclasses import fields, is_dataclass
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))

from observational_succ.causal_bayes import *
from observational_succ.cucc import actual_word,word_map
from observational_succ.talisman_carry_coherence import (
    native_carry_pairs,pp_carry_current,digit,transition,STATES)
from observational_succ.noncommuting_proof_transport import Instrument
from observational_succ.ascensio_observers import JointFamily

def plain(x):
    if isinstance(x,Q): return str(x)
    if is_dataclass(x): return {f.name:plain(getattr(x,f.name)) for f in fields(x)}
    if isinstance(x,dict): return {str(k):plain(v) for k,v in sorted(x.items(),key=lambda r:repr(r[0]))}
    if isinstance(x,(list,tuple)): return [plain(v) for v in x]
    if isinstance(x,(set,frozenset)): return [plain(v) for v in sorted(x,key=repr)]
    return x

def encoded(x):
    return json.dumps(plain(x),sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()

def digest(x): return sha256(encoded(x)).hexdigest()

def static(context,raw,columns,target):
    # Native marked family includes every occurrence. Dense field indices are
    # a transport chart, not replacements for the native marks.
    labels=tuple(raw)
    values=tuple(tuple(v) for v in zip(*columns.values()))
    family=JointFamily(context,tuple(columns),tuple(zip(labels,values)))
    codes={k:tuple(sorted(set(v),key=repr)) for k,v in columns.items()}
    n=len(labels)
    f=FiniteCarrier(n,tuple(Instrument(k,tuple(codes[k].index(a) for a in v),
                         tuple(range(n)),(True,)*n) for k,v in columns.items()),
                         context.source,context.basis)
    b=initial(f,(Q(1,n),)*n,version=context.version)
    names=tuple(columns)
    z=tree_budget(f,b,target,lambda s:names[len(s.public)],len(names))
    # Independent histogram of the final common mark partition.
    groups=defaultdict(list)
    for v,t in zip(values,target): groups[v].append(t)
    fin=sum(Q(len(g),n)*sum(Q(g.count(h),len(g))**2 for h in set(target)) for g in groups.values())
    assert z["brier_spent"]==fin-norm2(z["prior"])
    sheet=family.pair(*names[:2])
    sb=sheet_bayes(sheet,{w:Q(1,n) for w in labels})
    return dict(native_marks=labels,target=target,columns=columns,labels=codes,
                family=family,field=f,tree=z,sheet=sb,terminal_collision=fin)

def compact(z):
    b=z["tree"]
    return dict(rows=len(z["native_marks"]),prior=b["prior"],brier_spent=b["brier_spent"],
                green_spent=b["green_spent"],brier_cap=b["brier_cap"],
                green_cap=b["green_cap"],brier_remaining=b["brier_remaining"],
                green_remaining=b["green_remaining"],terminal_collision=z["terminal_collision"],
                joint=z["sheet"]["joint"],node_count=len(b["nodes"]),
                receipt_sha256=digest(z))

def main():
    c=Context("actual accelerated Collatz odd seeds 1..63","v1","first two valuations / endpoint mod 9")
    coll=tuple((x,*actual_word(x,3)) for x in range(1,64,2))
    assert all(word_map(w)(x)==end for x,w,end in coll)
    t=tuple(int(x%3==0) for x,_,_ in coll)
    cs=static(c,tuple(x for x,_,_ in coll),
              {"v0":tuple(w[0] for _,w,_ in coll),"v1":tuple(w[1] for _,w,_ in coll),
               "end":tuple(end%9 for _,_,end in coll)},t)
    rz=native_carry_pairs(6,4); r=rz["rows"]
    rs=static(Context("native selected RZ m=6 ell=4","v1","actual first carry / cut / third carry"),
              tuple(x["mark"] for x in r),
              {"first":tuple(x["rail"][0]["outgoing"] for x in r),
               "cut":tuple(x["source_cut"] for x in r),
               "third":tuple(x["rail"][2]["outgoing"] for x in r)},
              tuple(int(x["determinant"]>0) for x in r))
    pp=pp_carry_current(27,12,3); rows=pp["rows"]
    # Nontrivial target, fixed from marked edge ordinal, not a stochastic Collatz model.
    ps=static(Context("actual Ping-Pong 27 12 turns depth 3","v1","before / after ternary carry"),
              tuple(x["mark"] for x in rows),
              {"before":tuple(x["before"] for x in rows),"after":tuple(x["after"] for x in rows)},
              tuple(int(x["source"][1]%2==0) for x in rows))
    ref={}
    for b in (3,5,7):
        raw=tuple((c,s,t,*digit(c,s,t,b)) for c,s,t in product(STATES,range(b),range(b)))
        k=transition(b)
        ref[b]=dict(raw=raw,kernel=k,fisher=fisher((Q(1,4),)*4,k,(1,-1,-1,1)))
    f=FiniteCarrier(4,tuple(Instrument(k,v,(0,1,2,3),(True,)*4) for k,v in
                  {"x":(0,0,1,1),"copy":(0,0,1,1),"y":(0,1,0,1)}.items()),"XOR control","bits")
    b=initial(f,(Q(1,4),)*4,version="v1")
    costs={a.name:Q(1,20) for a in f.actions}
    xor=dict(one=plan(f,b,(0,1,1,0),costs,1),two=plan(f,b,(0,1,1,0),costs,2),
             tree=tree_budget(f,b,(0,1,1,0),lambda s:("x","copy","y")[len(s.public)],3))
    alternate=odds_gamma((1,1),((Q(3,4),Q(1,4)),(Q(1,4),Q(3,4)))*8)
    p=tuple((o/(1+o),1/(1+o)) for o in alternate["odds"])
    alternating_spend=sum(norm2(delta(q,r)) for q,r in zip(p,p[1:]))
    # Pairwise anticorrelation has all uniform marginals but no joint support.
    feasible=tuple(x for x in product(range(2),repeat=3) if
                   x[0]!=x[1] and x[1]!=x[2] and x[2]!=x[0])
    assert not feasible
    full=dict(collatz=dict(raw=coll,calibration=cs),rz=dict(raw=rz,calibration=rs),
              pingpong=dict(raw=pp,calibration=ps),uniform_reference=ref,xor=xor,alternate=alternate,
              classical_control=dict(feasible=feasible,confounding_observation=1,intervention=Q(1,2),
              exponential_midpoint=(Q(1,4),Q(1,2),Q(1,4)),fisher_midpoint=(Q(9,34),Q(16,34),Q(9,34))))
    summary=dict(scope="finite declared laws, not a selected-source frequency or physical claim",
                 collatz=compact(cs),rz=compact(rs),pingpong=compact(ps),
                 uniform_reference={b:dict(rows=len(z["raw"]),kernel=z["kernel"],
                   input=z["fisher"]["input"],output=z["fisher"]["output"],
                   fibres=z["fisher"]["fibres"],full_sha256=digest(z)) for b,z in ref.items()},
                 xor=dict(one=xor["one"]["action"],two=xor["two"]["action"],
                          two_value=xor["two"]["value"],spent=xor["tree"]["brier_spent"]),
                 alternating=dict(spent=alternating_spend,expected_bound=Q(1,2)),
                 controls=full["classical_control"],full_sha256=digest(full),
                 native_raw_sha256=dict(collatz=digest(coll),rz=digest(rz),pingpong=digest(pp)))
    return summary,full
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--full",action="store_true");args=ap.parse_args()
    s,f=main();print(json.dumps(plain(f if args.full else s),indent=2,sort_keys=True))
