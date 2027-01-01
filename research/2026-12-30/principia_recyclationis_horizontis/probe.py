"""Deterministic compact receipts; --full retains all raw frames/rows/marks."""
from dataclasses import asdict,is_dataclass
from fractions import Fraction as F
from hashlib import sha256
from random import Random
import argparse,json,sys
import recycling as RH


def plain(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return plain(asdict(x))
    if isinstance(x,dict):return {str(k):plain(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [plain(v) for v in x]
    return x


def digest(x):
    return sha256(json.dumps(plain(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()


def step(x):
    y=3*x+1;a=0
    while y%2==0:y//=2;a+=1
    return y,a


def literal_arrivals(x,y,n):
    ans=[]
    for z in range(1,x+1,2):
        u=z
        for j in range(n+1):
            if u==y:ans.append((z,j))
            u,_=step(u)
    return ans


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--full",action="store_true");a=ap.parse_args()
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    hostile=[];pulses={}
    for R in range(1,9):
        d=RH.silent_prefix(R);x=d["source"];N=d["cut"];fs=d["frames"]
        arr=RH.inverse_census(d["terminal"],x,N)
        assert [(v.source,v.depth) for v in arr]==[(x,N)]
        ci=tuple(f.c_impulse for f in fs);bi=tuple(f.b_impulse for f in fs)
        rf=d["right_frames"];rr=d["right_rows"]
        rci=tuple(f.c_impulse for f in rf);rbi=tuple(f.b_impulse for f in rf)
        rc=tuple(f.word.C for f in rf);rb=tuple(f.B for f in rf)
        dc=tuple(f.word.C-g.word.C for f,g in zip(fs,rf))
        db=tuple(f.B-g.B for f,g in zip(fs,rf))
        dci=tuple(f.c_impulse-g.c_impulse for f,g in zip(fs,rf))
        dbi=tuple(f.b_impulse-g.b_impulse for f,g in zip(fs,rf))
        cc=tuple(f.word.C for f in fs);bb=tuple(f.B for f in fs)
        native=R in (1,3,5,8)
        if native:
            assert RH.RHB.gamma(ci,1,3)==cc and RH.RHB.gamma(bi,1,3)==bb
            assert RH.RHB.gamma(cc,-1,3)==ci and RH.RHB.gamma(bb,-1,3)==bi
            for inp,out in ((rci,rc),(rbi,rb),(dci,dc),(dbi,db)):
                assert RH.RHB.gamma(inp,1,3)==out and RH.RHB.gamma(out,-1,3)==inp
        lit=(R in (1,3))
        if lit:
            for j,f in enumerate(fs[:N+1]):
                assert literal_arrivals(x,f.x,j)==[(x,j)]
        pulse=d["pulse"];pulses[R]=pulse
        row={k:v for k,v in d.items() if k not in ("frames","rows","right_frames","right_rows","word")}
        row.update(source_bit_length=x.bit_length(),only_arrival=arr[0],
                   frame_digest=digest(fs),row_digest=digest(d["rows"]),
                   C_digest=digest(cc),B_digest=digest(bb),
                   C_impulse_digest=digest(ci),B_impulse_digest=digest(bi),
                   right_frame_digest=digest(rf),right_row_digest=digest(rr),
                   right_C_digest=digest(rc),right_B_digest=digest(rb),
                   right_C_impulse_digest=digest(rci),right_B_impulse_digest=digest(rbi),
                   C_delta_digest=digest(dc),B_delta_digest=digest(db),
                   C_impulse_delta_digest=digest(dci),B_impulse_delta_digest=digest(dbi),
                   native_gamma_checked=native,literal_all_cut_census=lit)
        if a.full:row.update(frames=fs,rows=d["rows"],C=cc,B=bb,C_impulse=ci,B_impulse=bi,
                             right_frames=rf,right_rows=rr,right_C=rc,right_B=rb,
                             right_C_impulse=rci,right_B_impulse=rbi,
                             C_delta=dc,B_delta=db,C_impulse_delta=dci,B_impulse_delta=dbi)
        hostile.append(row)
    epoch=RH.RHB.first_birth(3,4)
    paid=[RH.RHB.paid_aperture(pulses[R],4,4,epoch) for R in (5,8)]
    assert all(paid[0][k]==paid[1][k] for k in ("binary","ternary","aperture"))
    rewrites=[]
    for x in (3,7,15,27,31,63,127,255,511,1023,2047):
        v=RH.leading_switch(x)
        rewrites.append(v)
    rng=Random(793066)
    holdouts=[];steps=complete=censored=0
    for i in range(128):
        x=2*rng.randrange(1,2**40)+1;n=rng.randrange(8,51)
        t=RH.RHB.self_lag(x,1,n)
        r=RH.completed_run_recharges(t)
        clock=RH.lag_one_clock(t)
        assert sum(v["actual_recharge"] for v in r)==t.recharge2
        steps+=len(t.steps);complete+=sum(not v["censored"] for v in r);censored+=sum(v["censored"] for v in r)
        row=dict(source=x,cut=n,stop=t.stopped,clock=clock,
                 pulse_count=len(r),complete=sum(not v["censored"] for v in r),
                 censored=sum(v["censored"] for v in r),runs_digest=digest(r),
                 tape_digest=digest(t))
        if a.full:row.update(tape=t,runs=r)
        holdouts.append(row)
    bank=RH.bank_cut(27,37)
    assert bank["least"]==15
    result=dict(scope="Finite exact witnesses; unbounded hostile FAMILY proved symbolically, no fixed-source infinite witness",
                hostile=hostile,symbolic_parameters=[RH.silent_parameters(R) for R in range(1,129)],
                paid_alias=paid,leading_switches=rewrites,delayed_bank=bank,
                holdouts=holdouts,holdout_compared_steps=steps,
                completed_run_pulses=complete,censored_run_pulses=censored)
    print(json.dumps(plain(result),sort_keys=True,indent=2))


if __name__=="__main__":main()
