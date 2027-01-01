"""Deterministic finite inverse cone and exact growth-certificate receipts."""
import json
import sys
from pathlib import Path
from observational_succ.talisman_terminal_exhaustion import (
    coverage_cone, pullback_snapshot, roof, exponent_words, count_envelope,
    check_growth_certificate, stopping_line, shell_certificate,
)
HERE=Path(__file__).parent

def proposals():return json.loads((HERE/"WEIGHTS.json").read_text())

def receipt():
    C=coverage_cone(255,10);B=coverage_cone(roof(255,1),9)
    f=pullback_snapshot(B["covered"],255);g=pullback_snapshot(B["exact_defect"],255)
    assert f["origins"]==C["covered"] and g["origins"]==C["exact_defect"]
    certs=[check_growth_certificate(p) for p in proposals()]
    stats=[]
    for j in (5,10,15):
        S=shell_certificate(j)
        stats.append(dict(j=j,k=S["k"],mass=S["cylinder_mass"],threshold=S["threshold"],
                         count_low=len(S["low"]),exceptional_count=len(S["exceptional"]),
                         exception_sample=S["exceptional"][:12],upper=S["upper_exception"]))
    return dict(scope="finite inverse coverage and exact certificate rows, not actual infinite defect",
                cone=C,transfer=dict(covered=f,finite_defect=g),
                cutoff_mutants=dict(valid=coverage_cone(7,5),
                                    naive=coverage_cone(7,5,naive=True),
                                    capped=coverage_cone(255,10,max_nodes=1)),
                fixed_depth=[dict(n=n,L=L,count=len(exponent_words(n,L)),envelope=count_envelope(n,L))
                             for n in range(1,6) for L in (8,12,16,20,24)],
                exact_rows=[dict(modulus=c["modulus"],rows=len(c["rows"]),min_slack=c["min_slack"],
                                 valid=c["valid"],p=c["p"],q=c["q"],start_weight=c["start_weight"],vmax=c["vmax"])
                            for c in certs],
                mutation=[check_growth_certificate({**p,"weights":{k:1 for k in p["weights"]}})["min_slack"]
                          for p in proposals()],
                lines=[stopping_line(100000,p) for p in proposals()],shells=stats)

if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--weights":
        out=check_growth_certificate(proposals()[int(sys.argv[2])])
    else:out=receipt()
    print(json.dumps(out,default=str,sort_keys=True,separators=(",",":")))
