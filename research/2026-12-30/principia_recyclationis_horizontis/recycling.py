"""Exact secondary recycling, co-terminal source admission and hostile silence.

All source/receiver coordinates exposed here are positive odd integers;
PP and EA preserve their native nonnegative half-index internally.
No statistical branch model, no assertion of universal termination.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
spec = spec_from_file_location("rh_native_horizons",
    ROOT / "research/2026-12-30/principia_renormalizationis_horizontis_bipolaris/horizons.py")
RHB = module_from_spec(spec)
sys.modules[spec.name] = RHB
spec.loader.exec_module(RHB)
EA = RHB.EA
PP = EA.PP


@dataclass(frozen=True)
class Arrival:
    source: int
    depth: int
    labels: tuple
    word: PP.Word
    q: int


def _marked(frame):
    """Authenticate a supplied frame's exact affine word and endpoint."""
    frame.verify()
    w = frame.word
    if w != PP.word(w.labels) or w.replay(frame.q) != frame.live:
        raise ValueError("nonrealized frame")
    return frame


def seam_receipt(left, right):
    """Common endpoint, arbitrary unequal clocks; retain both prefix carries."""
    _marked(left);_marked(right)
    if left.word.n < right.word.n or left.x != right.x:
        raise ValueError("not an oriented co-terminal pair")
    w,v = left.word,right.word
    s = PP.merger_at(w,v,left.q)
    assert s is not None and s["q1"]==right.q
    assert (s["left"],s["right"],s["end"]) == (left.source,right.source,left.live)
    Cdef = v.P*(w.H*left.x0+w.C)-w.P*(v.H*right.x0+v.C)
    Bdef = v.P*(w.H*left.source+left.B)-w.P*(v.H*right.source+right.B)
    assert Cdef == 2*Bdef == 0
    assert s["left"]-s["right"] == s["A"]*left.q+s["B"]
    return dict(left=left,right=right,seam=s,odd_residual=Cdef,half_residual=Bdef,
                source_credit=left.source-right.source,
                odd_credit=left.x0-right.x0)


def _inside_envelope(y,cap,d):
    return 2**d*(y+1) <= 3**d*(cap+1)


def inverse_census(end,cap,n):
    """Complete finite inverse cone for all positive odd z<=cap, j<=n.

    Necessary real envelope y+1<=(3/2)^remaining*(cap+1) cuts
    BOTH the depth and the unbounded inverse valuation alphabet.
    Returns all distinct (source,arrival depth), not just a sampled rival.
    """
    end,cap = RHB.odd(end),RHB.odd(cap)
    if type(n) is not int or n<0: raise ValueError("finite cut")
    todo=[(end,())];out={}
    while todo:
        y,labels=todo.pop()
        j=len(labels);d=n-j
        if not _inside_envelope(y,cap,d):continue
        if y<=cap:
            w=PP.word(labels);m=(y-1)//2
            q,r=divmod(m-w.U,w.P)
            assert r==0 and q>=0 and w.replay(q)==(end-1)//2
            a=Arrival(y,j,labels,w,q)
            assert (y,j) not in out or a==out[y,j]
            out[y,j]=a
        if not d or y%3==0:continue
        # 2^a y+2 <= 3 * maximum permitted parent (in x+1 coordinate).
        # The parity choice follows 2^a y=1 mod 3.
        a=2 if y%3==1 else 1
        while 2**(d-1)*(2**a*y+2)<=3**d*(cap+1):
            z,rem=divmod(2**a*y-1,3)
            assert rem==0 and z>0 and z%2
            t=PP.turn((z-1)//2)
            assert t["a"]==a and 2*t["end"]+1==y
            todo.append((z,(a,)+labels))
            a+=2
    return tuple(out[k] for k in sorted(out))


def bank_cut(source,n):
    """Literal full-cap co-terminal census, with exact nonlocal min seam."""
    source=RHB.odd(source)
    left=EA.history((source-1)//2,n)[0][-1]
    arrivals=inverse_census(left.x,source,n)
    assert arrivals and any(a.source==source and a.depth==n for a in arrivals)
    a=arrivals[0]   # smallest source, earliest arrival for that source
    right=EA.history((a.source-1)//2,a.depth)[0][-1]
    assert right.word==a.word and right.q==a.q
    return dict(arrivals=arrivals,least=a.source,arrival=a.depth,
                receipt=seam_receipt(left,right))


def rescale_selector(left,d):
    """Complete same-clock rank-drop test for z+1=(x+1)/2^d.

    This is ONE exact constructive family, not the entire inverse bank.
    Inverting the requested affine carry determines the entire rival word.
    Every rejection is typed; canonical replay authenticates an acceptance.
    """
    _marked(left)
    x=left.x0;w=left.word
    if type(d) is not int or d<1 or (x+1)%2**(d+1):
        raise ValueError("positive dyadic drop preserving positive odd origin")
    z=(x+1)//2**d-1
    if z<1 or z>=x:raise ValueError("not a smaller positive odd origin")
    P0=2**d
    Cprime,rem=divmod(w.C+(P0-1)*w.H,P0)
    Vprime=w.V-d
    out=dict(source=x,rival=z,depth=w.n,d=d,rank=Vprime,raw_C=Cprime,
             carry_remainder=rem,accepted=False)
    if rem or Vprime<w.n:
        return dict(out,reason="rank-or-carry")
    try:labels=EA.labels_from_carry(w.n,Vprime,Cprime)
    except ValueError:return dict(out,reason="ordered-carry")
    v=PP.word(labels)
    if (v.V,v.C)!=(Vprime,Cprime):
        return dict(out,reason="word")
    q,r=divmod((z-1)//2-v.U,v.P)
    if r or q<0 or v.target(q)!=left.live:
        return dict(out,reason="source-lift",word=v)
    right=EA.history((z-1)//2,w.n)[0][-1]
    assert right.word==v and right.q==q
    return dict(out,accepted=True,reason="authenticated",word=v,
                receipt=seam_receipt(left,right))


def leading_switch(source):
    """First non-1 letter of a nonroot source with a nonempty initial 1 rail."""
    source=RHB.odd(source)
    L=RHB.vp(source+1,2)-1
    if L<1:raise ValueError("no leading all-one rail")
    fs,_=EA.history((source-1)//2,L+1)
    left=fs[-1];a=left.word.labels[-1]
    assert left.word.labels==(1,)*L+(a,) and a>=2
    r=tuple(rescale_selector(left,d) for d in range(1,L+1))
    assert tuple(t["d"] for t in r if t["accepted"])==((1,) if a>=3 else ())
    return dict(L=L,a=a,frame=left,selectors=r)


def silent_parameters(R):
    """Construct an exact 2-adic exponent lift; no large seed materialization.

    3^(L+2) = 2^(R+4)-7 (mod 2^(R+5)), L>=4.
    Powers of 3 are exactly the units 1 or 3 modulo 8 at each 2^k.
    Here the required class is 1 modulo 8, so lift the even exponent.
    """
    if type(R) is not int or R<1:raise ValueError("positive recharge")
    target=2**(R+4)-7
    e=0
    for k in range(4,R+6):
        mod=2**k
        if pow(3,e,mod)!=target%mod:e+=2**(k-3)
        assert pow(3,e,mod)==target%mod
    period=2**(R+3)
    L=e-2
    if L<4:L+=((4-L+period-1)//period)*period
    assert L>=4 and pow(3,L+2,2**(R+5))==target
    return dict(R=R,L=L,period=period,residue=target,modulus=2**(R+5))


def silent_prefix(R,*,max_turns=2000):
    """Actual 1^L 2^2 1^R path whose entire co-terminal bank is silent.

    The no-rival proof is the inverse-word slope lemma in the manuscript.
    Do not interpret the finite prefix as a divergent trajectory.
    """
    p=silent_parameters(R);L=p["L"];N=L+2+R
    if N+1>max_turns:raise ValueError("large seed: use symbolic parameters or raise cut explicitly")
    x=2**(L+1)-1;m=(x-1)//2
    assert RHB.vp(3**(L+2)+7,2)==R+4
    fs,rows=EA.history(m,N+1)
    labels=(1,)*L+(2,2)+(1,)*R
    assert fs[N].word.labels==labels and fs[N+1].word.labels[-1]!=1
    assert fs[L-1].q>0 and all(f.q==0 for f in fs[L:])
    assert fs[L].live==3**L-1
    assert fs[L+1].live==3*(3**L-1)//4
    assert fs[L+2].live==9*(3**L-1)//16
    assert fs[L+2].live+1==(3**(L+2)+7)//16
    for j in range(3):
        f=fs[L+j]
        assert f.word.C==f.word.H+f.word.P-2*3**j*2**L
    for j in range(R+1):
        f=fs[L+2+j]
        assert f.word.C==f.word.H+14*2**L*3**j-f.word.P
    rf,rr=EA.history((fs[1].x-1)//2,N)
    anchor=fs[1]
    for j,(a,b) in enumerate(zip(fs[1:],rf)):
        assert a.x==b.x
        assert a.word.P==anchor.word.P*b.word.P
        assert a.word.H==anchor.word.H*b.word.H
        assert a.word.C==b.word.H*anchor.word.C+anchor.word.P*b.word.C
        assert a.B==b.word.H*anchor.B+anchor.word.P*b.B
        if j>=L+1:assert b.q==0
    e=RHB.crossing(fs[L+1].x,fs[L+2].x)
    assert (e.left["a"],e.right["a"],e.binary,e.ternary,
            e.next_binary,e.next_ternary,e.binary_recharge,e.ternary_loss)==(2,1,1,1,R,0,R,2)
    # Exact strict inequality beating all alternative word slopes in proof.
    assert 13<=x and F(2,3)**(L+1)<F(1,6)
    assert F(1,4)*x>F(1,6)*x+1
    assert F(fs[N].x)>=F(3,2)**N*x/4
    # All raw secondary C/B impulses retained; no normalized-flux substitute.
    for a,b in zip(fs,fs[1:]):
        assert b.word.C==3*a.word.C+b.c_impulse
        assert b.B==3*a.B+b.b_impulse
    return dict(parameters=p,source=x,cut=N,exhaustion=L,
                pulse_edge=L+1,pulse=e,frames=fs,rows=rows,right_frames=rf,right_rows=rr,
                terminal=fs[N].x,word=fs[N].word,credit=0,
                slope_margin=F(1,4)*x-F(1,6)*x-1)


def completed_run_recharges(tape):
    """Read witnessed renewal blocks of a genuine lag-1 tape.

    Incomplete tail is explicitly censored; final merge is separate.
    Original recharge remains available from the exact pair mark.
    """
    if tape.lag!=1 or tape.chronological_rows is None:
        raise ValueError("actual lag-one chronology required")
    labels=tuple(r["turn"]["a"] for r in tape.chronological_rows)
    out=[]
    for i,e in enumerate(tape.steps):
        if not e.switched or e.merged:continue
        a=labels[i+1];j=i+2
        while j<len(labels) and labels[j]==a:j+=1
        R=j-(i+1)
        if j==len(labels):
            out.append(dict(edge=i,label=a,observed_run=R,censored=True,
                            actual_recharge=e.binary_recharge))
            continue
        r=a*(R-1)+min(a,labels[j])
        assert r==e.binary_recharge
        out.append(dict(edge=i,label=a,observed_run=R,next_label=labels[j],
                        censored=False,actual_recharge=r))
    return tuple(out)


def admission_tape(source,n):
    """All origins AND delay offsets (not only the running bank minimum).

    Exact finite inverse census at each cut. A new offset is not a new source.
    Intended for bounded probes; the silent family uses an analytic certificate.
    """
    source=RHB.odd(source)
    fs,_=EA.history((source-1)//2,n)
    prev=set();origins=set();least=source;out=[]
    for j,f in enumerate(fs):
        a=inverse_census(f.x,source,j)
        marks={(v.source,j-v.depth) for v in a}
        ids={v.source for v in a}
        assert prev<=marks and origins<=ids
        l=min(ids)
        assert l<=least
        # Candidate source differs in the original word strictly before its
        # original primary rank exhausted. Compare actual shared prefix.
        for v in a:
            if v.source==source:continue
            k=0;rank=0
            for b,c in zip(f.word.labels,v.labels):
                if b!=c:break
                rank+=b;k+=1
            assert 2**rank <= (source-v.source)//2
            assert (source-v.source)//2 % 2**rank==0
            assert rank<=((source-1)//2).bit_length()-1
        out.append(dict(cut=j,least=l,credit=(source-l)//2,
                        increment=(least-l)//2,
                        marks=tuple(sorted(marks)),new_marks=tuple(sorted(marks-prev)),
                        new_origins=tuple(sorted(ids-origins))))
        prev=marks;origins=ids;least=l
    return tuple(out)


def lag_one_clock(tape):
    """Exact complementary rank variation and physical integer-height ledger.

    Uses only the nonmerging prefix; the terminal event is NOT a finite recharge.
    """
    if tape.lag!=1:raise ValueError("actual lag-one tape")
    if tape.source==tape.rival:return None
    steps=tuple(e for e in tape.steps if not e.merged)
    N=len(steps)
    f=tape.left_frames[N];g=tape.right_frames[N]
    u0=RHB.vp(tape.source-tape.rival,2)
    u=RHB.vp(f.x-g.x,2)
    V=f.word.V
    J=sum(max(0,e.left["a"]-e.right["a"]) for e in steps)
    A=tape.recharge2
    assert V==tape.rank_sum+J
    assert A+J+u0-u==V
    assert 2**V*f.x==3**N*tape.source*f.correction
    assert 2**u<=abs(f.x-g.x)<f.x
    assert 2**(A+J+u0)<3**N*tape.source*f.correction
    return dict(N=N,V=V,J=J,A=A,u0=u0,u=u,end=f.x,
                correction=f.correction,C=f.word.C,B=f.B)
