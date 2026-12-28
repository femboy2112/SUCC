"""Marked arithmetic evaporation on the authentic Ping-Pong carrier.

All source indices are nonnegative, x=2*m+1. All clocks are uncut.
No assumed physical information or energy law, no termination oracle.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from math import prod
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
PP_PATH = ROOT / "research/2026-12-26/principia_pingpong_arithmetici/pingpong.py"
spec = spec_from_file_location("ea_native_pingpong", PP_PATH)
PP = module_from_spec(spec)
sys.modules[spec.name] = PP
spec.loader.exec_module(PP)

from observational_succ.ascensio_observers import gamma, first_birth, masked_family


@dataclass(frozen=True)
class Frame:
    source: int
    word: PP.Word
    q: int
    live: int
    # Half-coordinate signed carry, not the nonnegative odd carry C.
    B: int
    # Incoming raw integer impulses, including the sign of B's.
    c_impulse: int
    b_impulse: int
    k: int
    h: int
    binary_birth: int
    ternary_change: int

    @property
    def x0(self): return 2*self.source+1

    @property
    def x(self): return 2*self.live+1

    @property
    def strain(self): return Q(self.word.P*self.live, self.word.H)

    @property
    def rho(self): return Q(self.word.P, self.word.H)

    @property
    def correction(self): return 1+Q(self.word.C, self.word.H*self.x0)

    @property
    def flux(self): return Q(self.b_impulse, self.word.H)

    def verify(self):
        w = self.word
        assert self.source == w.source(self.q)
        assert self.live == w.target(self.q)
        assert self.B == (w.C+w.H-w.P)//2
        assert 2*self.B == w.C+w.H-w.P
        assert w.P*self.live == w.H*self.source+self.B
        assert self.strain == self.source+Q(self.B, w.H)
        assert 2*self.strain == self.x0*self.correction-self.rho
        assert self.rho*self.x == self.x0*self.correction
        if self.live:
            assert 3*self.strain >= self.x0
            if w.n:  # every noninitial non-root odd output >=5
                assert 5*self.strain >= 2*self.x0
        return self


def history(m, n):
    """Use native PP.journal, retaining all chronological and rectangle marks."""
    if type(m) is not int or m < 0 or type(n) is not int or n < 0:
        raise ValueError("nonnegative source index and cut")
    frames = [Frame(m, PP.Word(), m, m, 0, 0, 0, 0, 0, 0, 0).verify()]
    rows = PP.journal(m, n, stop_root=False)
    for r in rows:
        old = frames[-1]
        w = r["word"]
        a = r["turn"]["a"]
        p = old.word.P
        b = p*(2-2**(a-1))
        f = Frame(m, w, r["q"], r["turn"]["end"], 3*old.B+b, p, b,
                  r["k"], r["h"], r["binary_birth"], r["ternary_change"]).verify()
        assert w.C == 3*old.word.C+p
        assert f.strain-old.strain == f.flux
        assert f.correction == old.correction*(1+Q(1, 3*old.x))
        assert r["turn"]["m"] == old.live
        assert old.q == r["q_before"]
        if old.q == 0:
            assert f.q == f.k == f.binary_birth == 0
            assert f.word.U == m and f.live == f.word.W
        frames.append(f)
    assert len(frames) == n+1
    return tuple(frames), rows


def inverse(end, labels):
    """Marked converse, including exact positivity and legality."""
    m = end
    if type(m) is not int or m < 0: raise ValueError("nonnegative index")
    for a in reversed(labels):
        u, d = PP.suffix(a)
        q, r = divmod(m, 3)
        if r != d: raise ValueError("terminal trit does not meet branch")
        start = (q << a)+u
        if PP.turn(start)["end"] != m: raise ValueError("unlawful converse")
        m = start
    return m


def gamma_receipt(frames, rows, shape=Q(1,2), rate=Q(1,5)):
    """Native Gamma, inverse, independently recovered recurrence lanes."""
    old = PP.gamma_channels(rows, shape, rate)
    for key, value in old["transformed"].items():
        if value:
            assert tuple(value) == gamma(old["raw"][key], shape, rate)
    ci = tuple(f.c_impulse for f in frames)
    bi = tuple(f.b_impulse for f in frames)
    c = gamma(ci, 1, 3)
    b = gamma(bi, 1, 3)
    assert tuple(c) == tuple(f.word.C for f in frames)
    assert tuple(b) == tuple(f.B for f in frames)
    assert gamma(c, -1, 3) == ci and gamma(b, -1, 3) == bi
    flux = tuple(f.flux for f in frames)
    plus, minus = (tuple(max(0, x) for x in flux),
                   tuple(max(0, -x) for x in flux))
    p, d = gamma(plus, 1, 1), gamma(minus, 1, 1)
    assert gamma(p, -1, 1) == plus and gamma(d, -1, 1) == minus
    assert tuple(frames[0].source+x-y for x,y in zip(p,d)) == tuple(f.strain for f in frames)
    return dict(pp=old,c_impulse=ci,b_impulse=bi,C=c,B=b,flux=flux,
                positive=plus,negative=minus,cumulative_positive=p,cumulative_negative=d)


def entropy_power(counts):
    """Exact exp(N H_nats) for positive integer masses, no floating logs."""
    c = tuple(counts)
    if not c or any(type(x) is not int or x <= 0 for x in c):
        raise ValueError("positive integer masses")
    N = sum(c)
    return Q(N**N, prod(x**x for x in c))


def ensemble(weights, depth):
    """Exact entropy identities for an explicitly declared weighted ensemble.

    Each column is a pushforward on the SAME marked source table. Values are
    exp(N H), so multiplicative identities are Shannon chain rules.
    """
    if not weights or any(type(m) is not int or m < 0 or type(w) is not int or w <= 0
                          for m,w in weights.items()):
        raise ValueError("nonnegative sources and positive integer masses")
    histories = {m:history(m,depth)[0] for m in weights}
    E0 = entropy_power(weights.values())
    result=[]
    for j in range(depth+1):
        states, records, joint, emissions = Counter(), Counter(), Counter(), Counter()
        for m,w in weights.items():
            f = histories[m][j]
            y, r = f.live, f.word.labels
            assert inverse(y,r) == m
            states[y] += w; records[r] += w; joint[(y,r)] += w
            if j: emissions[(y,r[-1])] += w
        es, er, ej = (entropy_power(c.values()) for c in (states,records,joint))
        assert ej == E0
        row=dict(j=j,state=es,record=er,joint=ej,record_given_state=ej/es,
                 state_given_record=ej/er,state_cells=len(states),record_cells=len(records))
        if j:
            row["emission_given_state"] = entropy_power(emissions.values())/es
            assert result[-1]["state"] == es*row["emission_given_state"]
            assert es <= result[-1]["state"] and er >= result[-1]["record"]
        result.append(row)
    return result


def cylinder_count(word, M):
    if type(M) is not int or M < 0: raise ValueError("finite source cap")
    return 0 if word.U > M else (M-word.U)//word.P+1


def ports(n, V, M):
    """After guaranteed primary exhaustion P>M, direct decoder aperture."""
    if any(type(x) is not int or x < 0 for x in (n,V,M)) or V < n or 2**V <= M or (n==0 and V):
        raise ValueError("uncut clocks and exhausted source cap required")
    H=3**n
    top=min(H-1, (H*(M+1))//2**n-1)
    d=0;mod=1
    while mod <= top:
        d+=1;mod*=3
    return dict(binary=M.bit_length(),ternary=d,upper=top,
                birth=first_birth(3,d) if d else 0)


def labels_from_carry(n,V,C):
    """Full ordered word recovered by AX1 suffix-carry formula."""
    if any(type(x) is not int or x<0 for x in (n,V,C)): raise ValueError("rank/carry")
    if n==0:
        if V or C: raise ValueError("nonempty rank")
        return ()
    out=[]
    for length in range(n,1,-1):
        remainder=C-3**(length-1)
        if remainder <= 0: raise ValueError("bad carry")
        a=(remainder & -remainder).bit_length()-1
        if a < 1: raise ValueError("bad valuation")
        out.append(a);C=remainder>>a;V-=a
    if C!=1 or V<1: raise ValueError("bad terminal letter")
    return tuple(out)+(V,)


def decode_ports(n,V,M,binary,ternary):
    """Direct after-exhaustion reconstruction; does not authenticate operands.

    Binary raw aperture is separate from TL. Ternary clipped aperture and
    canonical positive source/target bounds select the unique lift.
    """
    p=ports(n,V,M);P=2**V;H=3**n;Q2=2**p["binary"];Q3=3**p["ternary"]
    if not (type(binary) is type(ternary) is int and 0<=binary<Q2 and 0<=ternary<Q3):
        raise ValueError("noncanonical residues")
    m=(-binary*pow(H,-1,Q2))%Q2
    live=(ternary*pow(P,-1,Q3))%Q3
    if m>M or live>p["upper"]: raise ValueError("lift outside cap")
    B=P*live-H*m
    C=2*B-H+P
    w=PP.word(labels_from_carry(n,V,C))
    if (w.U,w.W,w.C)!=(m,live,C) or w.replay(0)!=live:
        raise ValueError("nonrealized marked lift")
    return dict(source=m,live=live,B=B,C=C,word=w,aperture=p)


def paid_decode(frame, M, epoch):
    """Use actual TL paired comparison on half-carry, plus external binary read."""
    w=frame.word; p=ports(w.n,w.V,M)
    if frame.source>M or frame.q or type(epoch) is not int or epoch<p["birth"]:
        raise ValueError("unpaid or not exhausted")
    d=p["ternary"];binary=frame.B%2**p["binary"];mod=3**d
    if d:
        family=masked_family(epoch,((3,d),),{"half-carry":frame.B})
        ((key,_operand),(phase,)),=family.rows
        assert key=="half-carry" and (phase*mod).denominator==1
        ternary=int(phase*mod)
        assert ternary==frame.B%mod
        context=family.context
    else:
        ternary=0;context=None
    out=decode_ports(w.n,w.V,M,binary,ternary)
    assert (out["word"],out["source"],out["live"],out["B"])==(w,frame.source,frame.live,frame.B)
    return dict(decoded=out,binary=binary,ternary=ternary,epoch=epoch,
                context=context,external_binary=True)


def activity(frames, start=0):
    """Exact compulsory a=1 signed-clock reserve on a non-root segment."""
    if not 0<=start<len(frames): raise ValueError("cut")
    f=frames[start:]
    if any(not v.live for v in f): raise ValueError("non-vacuum segment")
    L=min(v.x for v in f)
    word=f[-1].word.labels[start:]
    n=len(word);V=sum(word);D=2*n-V
    ones=word.count(1);spent=sum(max(0,a-2) for a in word)
    lower=Q(4*L,3*L+1)**n*Q(f[-1].x,f[0].x)
    assert D==ones-spent and Q(2)**D>=lower
    return dict(n=n,V=V,D=D,ones=ones,discharges=spent,min_x=L,lower=lower)


def rail_capacity(m,a):
    """Exact maximal homogeneous 1 or 2 rail from a nonvacuum index."""
    if type(m) is not int or m<=0 or a not in (1,2): raise ValueError("nonroot rail")
    v=m+1 if a==1 else m
    d=(v&-v).bit_length()-1
    return d if a==1 else d//2


def ancestor_budget(m,n):
    """Exact cap=m, all candidates and all arrival depths <= current clock.
    A smaller witness is a comparison, not a new executed edge.
    """
    frames,_=history(m,n)
    seen={}; current=list(range(m+1));out=[]; previous=m
    for j,f in enumerate(frames):
        for z,y in enumerate(current):
            if y not in seen or z<seen[y][0]: seen[y]=(z,j)
        z,k=seen[f.live]
        assert z<=previous
        rival=history(z,k)[0][-1];assert rival.live==f.live
        # Co-terminal exact rectangular seam, with actual q, not uniform shortcut.
        seam=PP.seam(f.word,rival.word)
        if seam is None: raise AssertionError("missing actual seam")
        witness=PP.merger_at(f.word,rival.word,f.q)
        assert witness["right"]==z and witness["end"]==f.live
        out.append(dict(n=j,least=z,arrival=k,spent=m-z,innovation=previous-z,
                        actual=f.word,rival=rival.word,q=f.q,rival_q=rival.q,
                        A=seam["A"],B=seam["B"],end=f.live))
        previous=z
        current=[PP.turn(y)["end"] for y in current]
    return out
