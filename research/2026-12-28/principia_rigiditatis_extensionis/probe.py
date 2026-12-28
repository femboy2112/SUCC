"""Exact finite hostile vs authentic receipts. No asymptotic inference."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import log
import json

from observational_succ.talisman_extension import (
    corrected_word, historical_conductor, literal_force_lock,
    shifted_cells, transport_support, hot_grid_bound,
)
from observational_succ.talisman_overlap import Overlap, aperture, certified_bank, charge


def digest(values):
    h=sha256()
    for v in values:
        b=v.to_bytes(max(1,(v.bit_length()+7)//8),"big")
        h.update(len(b).to_bytes(8,"big"));h.update(b)
    return h.hexdigest()


def summarize(o,M,states=None):
    c=charge(o,M,scaled=states,weights=tuple(p.p.bit_length() for p in o.ports))
    hist=Counter(c.bins)
    return {"occupied":len(hist),"largest_bin":max(hist.values()),
            "last_bin":hist[M-1],"collision":str(c.collision()),
            "mean_log_charge_over_log_M":round(sum(log(1+float(c.charged(i)))
                    for i in range(o.N))/o.N/log(M),9)}


def run(X):
    o=Overlap.replay(certified_bank(X))
    H=X//8
    windows=[]
    for M in (aperture(X),16*aperture(X)):
        r=literal_force_lock(o,M,H)
        assert r.D_entry==historical_conductor(o,o.start)
        assert r.delta and r.delta.denominator and (r.delta*r.L_entry).denominator==1
        entry_delta = r.delta*o.D
        assert entry_delta.denominator==1
        for i,n in enumerate(range(o.start,o.end+1)):
            assert (r.scaled[i]-o.scaled[n])%o.Q==0
            assert r.scaled[i]-o.scaled[n]==int(entry_delta)*16**i
            if i:
                assert r.scaled[i]==16*r.scaled[i-1]+int(o.D*o.force(n))
            if i<=H:
                assert M*(r.scaled[i]%o.D)//o.D==M-1
        # independent completed words: the overlapping suffix must agree
        # with the next start's prefix; do not round across an enclosure seam.
        d=(M.bit_length()-1)//4
        for n in range(o.start, o.start+min(23,o.N-1)):
            code=corrected_word(o,n,d+3,8)
            nxt=corrected_word(o,n+1,d+2,8)
            assert code is not None and nxt is not None and code%16**(d+2)==nxt
        windows.append({"M":M,"prescribed":M==aperture(X),
            "entry_D_bits":r.D_entry.bit_length(),"entry_L_bits":r.L_entry.bit_length(),
            "certified_lock_starts":H+1,"lock_density":str(F(H+1,o.N)),
            "lock_bound_numerator_bits":r.bound.numerator.bit_length(),
            "lock_bound_denominator_bits":r.bound.denominator.bit_length(),
            "distinct_entry_shift_sha256":digest((int(r.delta<0),abs(r.delta.numerator),r.delta.denominator)),
            "comparison_unwrapped_sha256":digest(r.scaled),
            "literal_forces_and_bank_preserved":True,
            "authentic":summarize(o,M),"comparison":summarize(o,M,r.scaled)})
    before=shifted_cells(o,16,F(0)); after=shifted_cells(o,16,F(1,7))
    shifts=tuple(F(pow(16,i,7),7) for i in range(o.N))
    support=transport_support(before,after,16,shifts)
    return {"X":X,"N":o.N,"a":o.start,"b":o.end,"bank":len(o.ports),
        "actual_source_sha256":digest(o.scaled),
        "rational_shift_support_1_over_7":list(support),
        "windows":windows}


if __name__=="__main__":
    print(json.dumps({"parent":"3f2cf4de8515416bad960d564e7b88f24a334336",
        "scope":"finite exact calibration; comparison entry varies by scale",
        "cylinder_count_calibration":{"grid":16**4,"M":16,"q":4,"K":1,"t":4,
            "bound":hot_grid_bound(16**4,16,4,1,4)},
        "cases":[run(2048),run(4096),run(12288)]},sort_keys=True,indent=2))
