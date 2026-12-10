"""Exact negative control retaining the four-lane states' reduced denominators."""
from fractions import Fraction as F
from math import gcd
import json


def main():
    u = v = F(0)
    prior_tail = F(1)
    rows = []
    for n in range(1,129):
        kick = sum(F(w,8*(n-1)+j) for j,w in ((1,4),(4,-2),(5,-1),(6,-1)))
        u = 16*u+kick
        q = u.denominator
        tail = F(1,q)
        force = 16*prior_tail-tail
        v = 16*v+force
        assert v.denominator==q and (15*v).denominator==(15*u).denominator
        assert v+tail==16**n and (v+tail)%1==0
        assert gcd(v.numerator,q)==1
        if n in (1,2,6,17,48,128):
            rows.append({"n":n,"denominator_bits":q.bit_length(),
                         "exact_selected_force_preserved":force==kick})
        prior_tail=tail
    print(json.dumps({"exact_denominator_matches":128,"literal_zero_seed":True,
                      "completed_locked_clocks":128,"rows":rows},indent=2))


if __name__=="__main__":
    main()
