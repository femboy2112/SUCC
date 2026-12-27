"""Exact rotor crib solver and finite BBP separation certificates."""
from collections import Counter
from fractions import Fraction as F
from math import comb
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sibling(name):
    spec = importlib.util.spec_from_file_location(name, HERE/(name+".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


TG = sibling("transgressionis_probe")
POLES = ((7,4),(4,-2),(3,-1),(2,-1))


def r(j):
    return sum((F(c,8*j-b) for b,c in POLES), F(0))


def raw_digits(N):
    """N exact raw symbols via the 17-primary critical transducer."""
    fs = TG.floors(N,17)
    return [(fs[n+1]+fs[n])%17 for n in range(N)]


def transcript(symbols, d, M):
    if d<1 or M<2 or (16**d-1)%M or len(symbols)<d:
        raise ValueError("illegal return transcript")
    B=16**d
    v=0
    for q in symbols[:d]:
        v=(16*v+q)%M
    out=[v]
    for j in range(len(symbols)-d):
        v=(16*v-B*symbols[j]+symbols[j+d])%M
        out.append(v)
    return tuple(out)


def crib255(reports):
    """All raw histories, at most three; no unobserved floor chosen."""
    if not reports or any(not 0<=k<255 for k in reports):
        raise ValueError("canonical nonempty 255 reports required")
    seeds=[(a,b) for a in range(17) for b in range(17)
           if (16*a+b)%255==reports[0]]
    out=[]
    for a,b in seeds:
        q=[a,b]
        for j in range(len(reports)-1):
            delta=(reports[j+1]-16*reports[j])%255
            if delta>127:
                delta-=255
            if not -16<=delta<=16 or not 0<=q[j]+delta<=16:
                break
            q.append(q[j]+delta)
        else:
            out.append(tuple(q))
    return tuple(out)


def crib17(reports):
    """17 gauge lifts for every difference transcript."""
    if any(not 0<=k<17 for k in reports):
        raise ValueError("canonical 17 reports required")
    out=[]
    for a in range(17):
        q=[a]
        for v in reports:
            q.append((q[-1]+v)%17)
        out.append(tuple(q))
    return tuple(out)


def continuation(crib, reports, d, M):
    """Try a given d-1 symbol crib on a large-prime return stream."""
    if len(crib)!=d-1 or M<17 or (16**d-1)%M:
        raise ValueError("unsupported crib")
    q=list(crib)
    for v in reports:
        prefix=0
        for a in q[-(d-1):] if d>1 else []:
            prefix=(16*prefix+a)%M
        k=(v-16*prefix)%M
        if k>16:
            return None
        q.append(k)
    return tuple(q)


def phase_intervals(N, K=8, Q=1, start=0):
    """Enclose Q x_n mod1 via exact fractional state and positive tail.
    Raise if a bracket straddles an integer rather than guessing.
    """
    out=[]
    for n,(L,S) in enumerate(TG.states(start+N-1,1)):
        if n<start:
            continue
        lo=F(S,L)+sum((r(n+j)/16**j for j in range(1,K+1)),F(0))
        hi=lo+F(1,16**K*(8*(n+K)+1)**2)
        lo*=Q
        hi*=Q
        a=lo.__floor__()
        if hi>=a+1:
            raise ArithmeticError("boundary crossed; refine tail")
        out.append((lo-a,hi-a,n))
    return out


def phase_dyadic_intervals(N,K=8,Q=1,start=0,bits=64):
    """Round each positive rational summand outward on a dyadic grid.
    This avoids sorting enormous rational denominators and retains a
    rigorous independent enclosure of the same phase.
    """
    unit=2**bits
    for n,(L,S) in enumerate(TG.states(start+N-1,1)):
        if n<start:
            continue
        tail=sum((r(n+j)/16**j for j in range(1,K+1)),F(0))
        upper=tail+F(1,16**K*(8*(n+K)+1)**2)
        nr=Q*unit*S
        lo=nr//L+(Q*unit*tail).__floor__()
        hi=(nr+L-1)//L+(Q*unit*upper).__ceil__()
        a=lo//unit
        if hi>=(a+1)*unit:
            raise ArithmeticError("dyadic boundary crossed; refine")
        yield lo-a*unit,hi-a*unit,n


def separation(N, K=8, Q=1, d=2, start=0):
    if N<2:
        raise ValueError("two or more starts required")
    bits=64
    unit=2**bits
    rows=sorted(phase_dyadic_intervals(N,K,Q,start,bits))
    gaps=[(rows[j+1][0]-rows[j][1],rows[j][2],rows[j+1][2])
          for j in range(N-1)]
    gaps.append((unit+rows[0][0]-rows[-1][1],rows[-1][2],rows[0][2]))
    gap,i,j=min(gaps)
    if gap<=0:
        raise ArithmeticError("unresolved separation; refine")
    k=0
    while 2**k*gap<unit:
        k+=1
    T=d
    while 16**T<=4*Q*2**k:
        T+=1
    return {"N":N,"start":start,"tail_terms":K,"phase_scale":Q,
            "phase_grid_bits":bits,"dyadic_lower_exponent":k,
            "adjacent_witness":[i,j],"certified_T":T}


def overlap_rows(q,N,d,M,maxT):
    """Incremental pair filtration of full overlapping transcripts."""
    reports=transcript(q,d,M)
    labels=[0]*N
    rows=[]
    for T in range(d,maxT+1):
        off=T-d
        cells={}
        nxt=[]
        for n,label in enumerate(labels):
            key=(label,reports[n+off])
            if key not in cells:
                cells[key]=len(cells)
            nxt.append(cells[key])
        labels=nxt
        counts=Counter(labels)
        total=sum(k*k for k in counts.values())
        rows.append({"T":T,"distinct":len(counts),"largest_fiber":max(counts.values()),
                     "off_diagonal_pairs":total-N,"C":str(F(total,N*N))})
    return rows


def temporal_rows(z,N,maxT):
    """Conditional collision survival on the exact clipped alphabet."""
    labels=[0]*N
    prior=F(1)
    out=[]
    for j in range(maxT):
        cells={}
        new=[]
        for n,label in enumerate(labels):
            b=z[n+j]
            if not 0<=b<16:
                raise ValueError("not clipped")
            key=(label,b)
            if key not in cells:
                cells[key]=len(cells)
            new.append(cells[key])
        labels=new
        counts=Counter(labels)
        C=F(sum(k*k for k in counts.values()),N*N)
        excess=16*C/prior-1
        assert excess>=0
        out.append({"j":j+1,"C":str(C),"conditional_excess":str(excess),
                    "16_power_C":str(16**(j+1)*C)})
        prior=C
    return out


def carry_list(B,T):
    k=0
    while 16**(k+1)<=(8*B+1)**2:
        k+=1
    J=min(T,2*(T//(k+1))+3)
    return J,2*sum(comb(T,j) for j in range(J+1))


def receipt():
    N=1024
    specs=((2,255,1),(7,(16**7-1)//15,15))
    certs=[separation(N,8,Q,d) for d,M,Q in specs]
    maxT=max(c["certified_T"] for c in certs)
    q=raw_digits(N+maxT)
    results=[]
    for (d,M,Q),cert in zip(specs,certs):
        T=cert["certified_T"]
        rows=overlap_rows(q,N,d,M,T)
        # independent prefix transport oracle for every frame
        fs=TG.floors(N+maxT,M)
        observed=transcript(q,d,M)
        assert all(v==(fs[j+d]-fs[j])%M for j,v in enumerate(observed))
        assert rows[-1]["off_diagonal_pairs"]==0
        results.append({"d":d,"M":M,"certificate":cert,"filtration":rows})
    # Disjoint late-start holdout. It is not used to choose the theorem,
    # which is entirely deterministic; do not tune from the observed rows.
    B=2048; holdN=B
    hold=separation(holdN,8,1,2,B)
    holdT=hold["certified_T"]
    hold_q=raw_digits(B+holdN+holdT)[B:]
    hold_rows=overlap_rows(hold_q,holdN,2,255,holdT)
    assert hold_rows[-1]["off_diagonal_pairs"]==0
    return {"scope":"exact finite authentic BBP separation; fixed N, increasing T; no normality inference",
            "late_holdout":{"certificate":hold,"filtration":hold_rows},
            "N":N,"raw_symbol_count":len(q),"raw_16_count":q.count(16),
            "return_cribs":results,
            "temporal_clipped_filtration":temporal_rows([v%16 for v in q],N,maxT)}


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
