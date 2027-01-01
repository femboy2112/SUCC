"""Exact constructive/discriminative distinction on native marked sources.

The virtual pole is relative to a report and a requested operation, not an
additional physical degree of freedom. All finite diagnostics retain raw
witnesses; no selected-source limiting or global Collatz theorem is asserted.
"""
from collections import Counter
from fractions import Fraction as F
from math import lcm, prod

from observational_succ.talisman_causal_machine import (
    gamma_word, decode_gamma, cylinder, check_word, sector, chiral_sector,
    compose_gamma,
)
from observational_succ.talisman_entanglement import nat_address, odd_arrow
from observational_succ.talisman_overlap import signed_taps
from observational_succ.talisman_tensor import gamma_one, gamma_inverse
from observational_succ.duck_bbp import forcing, lifted_orbit


def live_observation(x, clock=0, origin=None):
    """Three construction labels; the virtual pole is the missing D chirality."""
    a, y = odd_arrow(x)
    origin = x if origin is None else origin
    odd_arrow(origin)
    s = sector(x)
    orientation = (-1)**a
    rug = orientation if s == "D" else 0
    coarse = tuple(int(s == q) for q in ("A", "V", "D"))
    refined = coarse + (rug,)
    if s != "S":
        assert orientation == -coarse[0] + coarse[1] + rug
        assert y % 3 == orientation % 3
    else:
        assert x == y == 1 and a == 2
    return dict(mark=nat_address((43, origin, clock)), origin=origin, clock=clock, x=x, y=y,
                letter=a, sector=s, form=chiral_sector(x), orientation=orientation,
                rug=rug, coarse=coarse, refined=refined, terminal=(s == "S"))


def fibre_audit(seeds):
    """Finite relative rank and exact collision debt, with all raw marks."""
    rows = tuple(live_observation(x, i) for i, x in enumerate(seeds))
    if not rows or any(r["terminal"] for r in rows):
        raise ValueError("nonempty live cohort")
    c = Counter(r["sector"] for r in rows)
    d = Counter(r["form"] for r in rows)
    pairs = tuple((a["mark"], b["mark"]) for i, a in enumerate(rows)
                  for b in rows[i+1:] if a["sector"] == b["sector"]
                  and a["orientation"] != b["orientation"])
    assert len(pairs) == d["D+"] * d["D-"]
    return dict(rows=rows, coarse_counts=dict(c), refined_counts=dict(d),
                coarse_rank=len(c), refined_rank=len(d), unresolved_pairs=pairs,
                extra_rank=int(bool(d["D+"] and d["D-"])))


def causal_prefix(seed, n):
    """Keep exact state/letter/mark even where the coarse report aliases."""
    if type(n) is not int or n < 0:
        raise ValueError("nonnegative horizon")
    rows = []; x = seed
    for i in range(n+1):
        r = live_observation(x, i, origin=seed)
        rows.append(r); x = r["y"]
    return tuple(rows)


def late_split(k):
    """Genuine varying-origin histories with equal coarse reports until k."""
    if type(k) is not int or k < 1:
        raise ValueError("positive split clock")
    x, y = 2**(k+1)-1, 2**(k+2)-1
    a, b = causal_prefix(x, k), causal_prefix(y, k)
    assert tuple(r["sector"] for r in a[:-1]) == ("A",)*k
    assert tuple(r["sector"] for r in b[:-1]) == ("A",)*k
    assert a[-1]["sector"] != "A" == b[-1]["sector"]
    return dict(k=k, left=a, right=b)


def ordered_coupling(word):
    """Normalized affine carry, exact domain and every marked prefix."""
    G = gamma_word(word)
    j = cylinder(G)
    path = check_word(j["residue"], G["word"])
    assert decode_gamma(G["n"], G["A"], G["C"]) == G["word"]
    return dict(gamma=G, domain=j, states=path,
                slope=F(G["H"], G["P"]), coupling=F(G["C"], G["P"]),
                counts=tuple(sum((a==1 if s==0 else a==2 if s==1 else a>=3)
                                 for a in G["word"]) for s in range(3)))


def coupling_composition(w, v):
    """Cocycle of the native Gamma affine maps, not an independent state."""
    a,b,c=ordered_coupling(w),ordered_coupling(v),ordered_coupling(tuple(w)+tuple(v))
    assert c["slope"]==a["slope"]*b["slope"]
    assert c["coupling"]==b["slope"]*a["coupling"]+b["coupling"]
    assert c["gamma"]==compose_gamma(a["gamma"],b["gamma"])
    return a,b,c


POLES = (7,4,3,2)
SIGNED = (4,-2,-1,-1)


def fourth_pole(clocks, omitted=3):
    """Four distinct exact forcing rows; a normalized annihilating readout
    for three actual BBP lanes, preserving the fourth at any paid ticks.
    """
    clocks = tuple(clocks)
    if (len(clocks)!=4 or any(type(n) is not int or n<1 for n in clocks)
            or tuple(sorted(set(clocks)))!=clocks or omitted not in range(4)):
        raise ValueError("four increasing positive clocks and valid lane")
    x = tuple(8*n for n in clocks)
    keep = tuple(j for j in range(4) if j!=omitted)
    w = tuple(F(prod(t-POLES[j] for j in keep),
                prod(u-t for u in x if u!=t)) for t in x)
    w = tuple(z/w[-1] for z in w)
    M = tuple(signed_taps(n) for n in clocks)
    responses = tuple(sum((w[i]*M[i][j] for i in range(4)),F(0))
                      for j in range(4))
    assert all(responses[j]==0 for j in keep)
    expected = (F(SIGNED[omitted]*prod(POLES[omitted]-POLES[j] for j in keep),
                  prod(t-POLES[omitted] for t in x)) /
                F(prod(x[-1]-POLES[j] for j in keep),
                  prod(u-x[-1] for u in x[:-1])))
    assert responses[omitted]==expected!=0
    # Lift the signed four-lane prefix, including authentic zero and each
    # integer numerator at a common local conductor, prior to any reduction.
    N=clocks[-1]
    taps=tuple(signed_taps(n) for n in range(1,N+1))
    D=lcm(*(z.denominator for row in taps for z in row))
    impulses=(F(0),)+tuple(sum(row,F(0)) for row in taps)
    states=gamma_one(impulses)
    assert gamma_inverse(states)==impulses
    assert states[-1]==lifted_orbit(N)
    assert all(impulses[n]==forcing(n) for n in range(1,N+1))
    assert all((D*z).denominator==1 for z in states)
    assert all((D*z).denominator==1 for row in taps for z in row)
    raw=tuple(dict(clock=n, mark=nat_address((44,n)), state=states[n],
                   numerator=int(D*states[n]), winding=states[n]//1,
                   taps=tuple((nat_address((44,n,j)),z,int(D*z))
                              for j,z in enumerate(taps[n-1])) if n else ())
              for n in range(N+1))
    # Causal readout uses adjacent unwrapped states, not sparse phases.
    readout=sum((w[i]*(states[n]-16*states[n-1])
                  for i,n in enumerate(clocks)),F(0))
    assert readout==responses[omitted]
    return dict(clocks=clocks, omitted=omitted, weights=w, matrix=M,
                responses=responses, residual=readout, conductor=D, raw=raw)


def rational_null_witness(clocks):
    """Nonzero coefficient perturbation invisible at three forcing ticks.
    This is a labelled source-model mutation, never an authentic orbit.
    """
    clocks=tuple(clocks)
    if (len(clocks)!=3 or any(type(n) is not int or n<1 for n in clocks)
            or len(set(clocks))!=3):
        raise ValueError("three distinct positive ticks")
    x=tuple(8*n for n in clocks)
    d=tuple(F(prod(p-t for t in x),
              SIGNED[j]*prod(p-q for q in POLES if p!=q))
            for j,p in enumerate(POLES))
    assert all(sum((a*b for a,b in zip(d,signed_taps(n))),F(0))==0
               for n in clocks)
    assert all(d)
    return d


def sector_transition_census(seeds):
    """Complete point reports and their signed dynamic closure defects.
    A section is chosen from actual representatives, never from a fake state.
    Boundary S is a target only; source cohort is live.
    """
    rows=tuple(live_observation(x,i) for i,x in enumerate(seeds))
    if not rows or any(r["terminal"] for r in rows):
        raise ValueError("nonempty live cohort")
    refs={}
    for r in rows: refs.setdefault(r["sector"],r)
    if set(refs)!={"A","V","D"}: raise ValueError("all live source sectors")
    states=("A","V","D","S")
    result=[]
    for r in rows:
        nxt=sector(r["y"]); ref=refs[r["sector"]]; predicted=sector(ref["y"])
        nextvec=tuple(int(nxt==s) for s in states)
        defect=tuple(int(nxt==s)-int(predicted==s) for s in states)
        assert sum(defect)==0
        result.append(dict(raw=r, next=nxt, next_vector=nextvec,
                           reference_mark=ref["mark"], reference_x=ref["x"],
                           predicted=predicted, signed_defect=defect))
    return dict(rows=tuple(result), section=refs,
                transition_classes=tuple(sorted({(r["raw"]["sector"],r["next"])
                                                 for r in result})))


def native_section_seam(representatives=(3,9,13,1)):
    """Exact B T P T S seam for the sector quotient, on all four reports."""
    labels=("A","V","D","S")
    representatives=tuple(representatives)
    if tuple(map(sector,representatives))!=labels:
        raise ValueError("one real representative in each sector")
    section=dict(zip(labels,representatives)); result=[]
    for s,x in section.items():
        a=live_observation(x); z=a["y"]; b=live_observation(z,1,origin=x)
        mid=sector(z); r=section[mid]; c=live_observation(r,1,origin=r)
        direct=sector(b["y"]); predicted=sector(c["y"])
        seam=tuple(int(direct==q)-int(predicted==q) for q in labels)
        # P T S sends e_s to e_z-e_r; evaluation by B T gives this seam.
        assert sum(seam)==0 and (mid==sector(r))
        result.append(dict(input=s, actual=(a,b), hidden_pair=(z,r),
                           representative=c, direct=direct,
                           compressed=predicted, seam=seam))
    return dict(labels=labels, section=section, rows=tuple(result))
