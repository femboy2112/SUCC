"""Deterministic exact fixed-source holdouts and controls (optional full marks)."""
from dataclasses import asdict,is_dataclass
from fractions import Fraction as F
from hashlib import sha256
from random import Random
import argparse,json,sys
from horizons import self_lag,comparison,crossing,shared_prefix,dirichlet,repeated_block,paid_aperture,first_birth,shells,PP


def plain(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return plain(asdict(x))
    if isinstance(x,dict):return {str(k):plain(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [plain(v) for v in x]
    return x


def serial(x):return json.dumps(plain(x),sort_keys=True,separators=(",",":"))
def digest(x):return sha256(serial(x).encode()).hexdigest()


def summary(t,full=False):
    checks=dict(source=t.source,rival=t.rival,lag=t.lag,stop=t.stopped,nonmerge=t.prefix_nonmerge,
                switches=sum(e.switched for e in t.steps),
                merge_edge=bool(t.steps and t.steps[-1].merged),
                rank=t.rank_sum,recharge=t.recharge2,signed_loss=t.signed_loss3,
                positive_loss=t.positive_loss3,negative_loss=t.negative_loss3,
                correction=t.correction_product,height_bits=t.correction_height.bit_length(),
                binary_Z1=dirichlet(t,1),ternary_Z1=dirichlet(t,1,channel="ternary"),
                full_digest=digest(t),gamma_C_digest=digest(t.C_delta),gamma_B_digest=digest(t.B_delta),
                steps_digest=digest(t.steps))
    k=next((i for i,f in enumerate(t.left_frames) if not f.q),None)
    checks["primary_exhaustion"]=k
    checks["post_exhaustion_recharge"]=None if k is None else sum(
        e.binary_recharge for i,e in enumerate(t.steps) if i>=k and not e.merged)
    if t.source!=t.rival:
        p=shared_prefix(t)
        checks["shared_prefix"]={k:v for k,v in p.items() if k!="step"}
    if full:checks["full"]=t
    return checks


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--full",action="store_true");args=ap.parse_args()
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    rng=Random(364019)
    examples=[]
    for x in (1,3,27,703,10087,2**20-1,2**64-1):
        for lag in (1,3):
            examples.append(summary(self_lag(x,lag,96),args.full))
    holdouts=[];comparison_steps=0;switches=0;mergers=0
    for i in range(192):
        x=2*rng.getrandbits(rng.randrange(1,97))+1
        lag=rng.randrange(1,9)
        t=self_lag(x,lag,48)
        comparison_steps+=len(t.steps);switches+=sum(e.switched for e in t.steps)
        mergers+=int(t.stopped is not None)
        holdouts.append(summary(t,args.full))
    adversaries=[]
    for k,j in ((2,1),(7,4),(31,12),(64,23)):
        x=3+2**(k+1)*3**(j-1)
        e=crossing(x,13)
        assert (e.next_binary,e.next_ternary)==(k,j)
        p=paid_aperture(e,5,3,first_birth(3,3))
        adversaries.append(dict(binary_depth=e.next_binary,ternary_depth=e.next_ternary,
                                switch=e,paid=p))
    periods=[]
    for labels in ((1,),(2,),(3,),(1,3),(2,1,4)):
        w=PP.word(labels*20);x=2*w.source(1)+1
        a=repeated_block(x,labels,20)
        periods.append({k:v for k,v in a.items() if k!="frames"})
    # Cross-check digest is the independent RZ-02 binary finite shell grid
    # in the exact same JSON convention; the sister implementation is
    # tested in its own checkout, not imported into the Collatz branch.
    shell_grid=[[a,b,list(shells(a-b,2,8))] for a in range(256) for b in range(256)]
    result=dict(scope="Finite actual selected lagged paths; no global Collatz conclusion",
                canonical=examples,holdouts=holdouts,holdout_steps=comparison_steps,
                holdout_switches=switches,holdout_stops=mergers,
                hostile_joint=adversaries,repeated_blocks=periods,
                binary_shell_grid_sha256=digest(shell_grid),
                binary_shell_grid_rows=len(shell_grid))
    print(json.dumps(plain(result),sort_keys=True,indent=2))


if __name__=="__main__":main()
