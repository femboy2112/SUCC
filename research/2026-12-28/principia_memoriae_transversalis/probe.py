"""Fresh exact arithmetic probes with marked periodic wrong-entry control."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import lcm,log
import json

from observational_succ.talisman_overlap import Overlap,aperture,certified_bank,charge
from observational_succ.talisman_memory import (
    lag_deletion,chronology_key,chronology_labels,mixed_difference,completed_words,
    seam_threshold,memory_profile,periodic_entry,digits,fiber,entropy,
)


def digest(values):
    h=sha256()
    for v in values:
        assert v>=0
        b=v.to_bytes(max(1,(v.bit_length()+7)//8),"big")
        h.update(len(b).to_bytes(8,"big"));h.update(b)
    return h.hexdigest()


def summary(o,rec,k,w):
    p=memory_profile(o,rec.completed,rec.d,k,w)
    D=rec.d*log(16)-p["Hd"]
    L=k*log(16)-p["Hk"]+sum(log(16)-v for v in p["local"])
    R=sum(p["memory"]); Q=sum(p["charged_memory"])
    assert abs(D-L-R)<1e-9
    assert abs(p["Hd"]-p["Hk"]-sum(p["innovation"]))<1e-9
    W=sum(w); missing=max(lag_deletion(o,w)[1:])
    if missing<W: assert abs(Q-R)<=2*(rec.d-k)*(-log(1-missing/W))+1e-9
    def rounded(x):return round(x,9)
    return {"word_sha256":digest(rec.completed),"raw_word_sha256":digest(rec.raw),
            "unwrapped_completion_carry_sha256":digest(rec.carry),
            "completed_endpoint_sha256":digest((rec.integer,)),"completion_depth":rec.tail_depth,
            "occupied_words":len(set(rec.completed)),
            "local_deficit":rounded(L),"remote_memory":rounded(R),
            "charge_cross_ratio_memory":rounded(Q),"total_deficit":rounded(D),
            "innovation":[rounded(v) for v in p["innovation"]],
            "remote_increment":[rounded(v) for v in p["memory"]]}


def run(X):
    o=Overlap.replay(certified_bank(X))
    w=tuple(p.p.bit_length() for p in o.ports)
    missing=lag_deletion(o,w); W=sum(w)
    assert missing[0]==W
    ports=chronology_key(o)
    labels=tuple(chronology_labels(ports,n) for n in range(o.start,o.end+1))
    assert len(set(labels))==o.N
    for ls in ((1,),(2,3),(1,2,4,8)):
        for n in range(o.start,o.start+17):
            a,b=mixed_difference(o,n,ls); assert a%o.Q==b
            for p in o.ports: assert (b%p.p!=0)==all(h%p.order for h in ls)
    # Prescribed scale: exact charge, self-restored multiplicity and seam.
    M=aperture(X);d=(M.bit_length()-1)//4
    rec=completed_words(o,d)
    C=charge(o,M,weights=w)
    f=fiber(o,rec.raw,w)
    assert C.bins==rec.raw and C.multiplicity==f.count
    for i,v in enumerate(f.charge): assert v==1+F(o.N,M)*C.charged(i)
    seam=tuple(seam_threshold(a,b,d,c) for a,b,c in zip(rec.raw,rec.completed,rec.carry))
    B=sum(log(1+float(C.charged(i))) for i in range(o.N))/o.N
    # Deeper finite off-schedule: remote memory is visible even though
    # the prescribed finite aperture has only one digit.
    d_deep=12;k=1; starts=(X//8//256)*256
    ce=periodic_entry(o,starts,d_deep,2)
    actual=completed_words(o,d_deep)
    fake=completed_words(o,d_deep,scaled=ce.scaled)
    words=tuple(digits(v,d_deep) for v in fake.completed[:starts])
    for i,row in enumerate(words):
        assert row==tuple(ce.period[(i+j)%len(ce.period)] for j in range(d_deep))
    for j in range(d_deep-1):
        assert set(Counter(row[j:j+2] for row in words).values())=={starts//256}
    alpha=starts/o.N; forced=(d_deep-2)*log(16)
    assert abs(entropy(fake.completed[:starts])-2*log(16))<1e-10
    A=summary(o,actual,k,w); Fm=summary(o,fake,k,w)
    assert Fm["remote_memory"]+1e-8>=alpha*forced-log(2)
    return {"X":X,"N":o.N,"I":[o.start,o.end],"ports":len(o.ports),
        "weight_total":W,"max_offdiag_missing_weight":max(missing[1:]),
        "max_deleted_fraction":str(F(max(missing[1:]),W)),
        "locator_primes":[p.p for p in ports],"locator_period":lcm(*(p.order for p in ports)),
        "authentic_unwrapped_sha256":digest(o.scaled),
        "prescribed":{"M":M,"raw_cells_sha256":digest(rec.raw),"complete_cells_sha256":digest(rec.completed),
            "seam_threshold_histogram":dict(sorted(Counter(seam).items())),
            "mean_log1p_charge":round(B,9)},
        "off_schedule":{"d":d_deep,"k":k,"order":ce.order,"controlled_starts":starts,
            "entry_conductor_bits":ce.D_entry.bit_length(),"entry_complement_bits":ce.L_entry.bit_length(),
            "local_two_word_uniform":True,"controlled_memory":round(forced,9),
            "full_window_memory_floor":round(alpha*forced-log(2),9),
            "entry_shift_sha256":digest((int(ce.delta<0),abs(ce.delta.numerator),ce.delta.denominator)),
            "comparison_unwrapped_sha256":digest(ce.scaled),
            "authentic":A,"comparison":Fm}}


if __name__=="__main__":
    print(json.dumps({"parent":"3c90897bc85f5c1de16e27f3f30d3e207cf7a145",
        "scope":"finite exact arithmetic; logs descriptive; no normality result",
        "cases":[run(3072),run(6144),run(10240)]},sort_keys=True,indent=2))
