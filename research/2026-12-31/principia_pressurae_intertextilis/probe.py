"""Deterministic raw receipts, not an infinite trajectory experiment."""
from fractions import Fraction as F
import json
from observational_succ.talisman_intertextile_pressure import (
    pressure_tape,pressure_zappa,geodesic_quadrature,chord,
    harmonic_cap,sparse_language,low_fraction,
)
from observational_succ.talisman_causal_machine import gamma_word,cylinder

def receipt():
    w=(1,2,3,1)
    c=cylinder(gamma_word(w))
    a,b=c["residue"],c["residue"]+101*c["modulus"]
    traces=[pressure_tape(x,n) for x,n in ((1,4),(27,7),(69,4))]
    return dict(scope="finite actual integer histories and marked moving-origin mutant",
                harmonic_cap=harmonic_cap(),tail_caps=[harmonic_cap(k) for k in (1,4,8,16)],
                low_fractions=[low_fraction(k) for k in range(5)],
                traces=traces,
                chords=[chord(t,0,len(t["rows"])) for t in traces],
                quadrature=[geodesic_quadrature(t) for t in traces],
                rz=pressure_zappa(27,4,12),
                steady_rz=pressure_zappa(1,2,12),
                alias=[pressure_tape(x,len(w)) for x in (a,b)],
                sparse_language=sparse_language(20))

if __name__=="__main__":
    print(json.dumps(receipt(),default=str,sort_keys=True,separators=(",",":")))
