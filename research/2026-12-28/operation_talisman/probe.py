"""Deterministic exact overlap receipts; run from repo with PYTHONPATH=."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, log
import json

from observational_succ.talisman_overlap import Overlap, aperture, certified_bank, charge


def digest(states):
    h=sha256()
    for n in states:
        b=n.to_bytes(max(1,(n.bit_length()+7)//8),"big")
        h.update(len(b).to_bytes(8,"big"));h.update(b)
    return h.hexdigest()


def summarize(o,M,states=None):
    # Integer log-scale weights, never an approximation to an asserted
    # real-weight identity: the theorem allows every positive weight.
    C=charge(o,M,weights=tuple(p.p.bit_length() for p in o.ports),scaled=states)
    counts=Counter(C.bins)
    hot=sum(v for _,v in counts.most_common(isqrt(M)))
    lmin=min(p.order for p in o.ports)
    bound=F(M*((o.N+lmin-1)//lmin),o.N)
    gap=max(C.degree(i)-C.charged(i) for i in range(o.N))
    assert 0<=gap<=bound
    # Floating log is descriptive ONLY; all charge and collision checks exact.
    E=sum(log(1+float(C.charged(i))) for i in range(o.N))/o.N
    return {"collision":str(C.collision()),"occupied":len(counts),
            "maximum_count":max(counts.values()),
            "top_sqrt_M_mass":str(F(hot,o.N)),
            "max_degree_charge_gap":str(gap),"exact_gap_bound":str(bound),
            "mean_log1p_charge_diagnostic":round(E,9)}


def receipt(X):
    o=Overlap.replay(certified_bank(X))
    M=aperture(X)
    locked,forces=o.locked_control()
    assert all(0<f<o.force(n+1) for n,f in zip(range(o.start,o.end),forces))
    windows=[{"M":m,"prescribed":m==M,"authentic":summarize(o,m),
              "locked_comparison":summarize(o,m,locked)}
             for m in (M,16*M)]
    return {"X":X,"bank_selector":"conservative exact sufficient order witness",
            "primes":[p.p for p in o.ports],"orders":[p.order for p in o.ports],
            "overlap":[o.start,o.end],"N":o.N,
            "D_bits":o.D.bit_length(),"Q_bits":o.Q.bit_length(),"L_bits":o.L.bit_length(),
            "source_sha256":digest(o.scaled),
            "locked_window_sha256":digest(locked),
            "all_locked_forces_positive_below_literal":True,"windows":windows}


if __name__=="__main__":
    print(json.dumps({"base":"52ae61d28721afcf42dc6316aaab008d1ef2da91",
                      "scope":"finite calibration, no asymptotic assertion",
                      "cases":[receipt(1024),receipt(8192)]},indent=2,sort_keys=True))
