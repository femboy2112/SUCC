"""Cost above the optimal circular occupancy profile, checked two ways."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json
import sys
from mirror_energy_probe import de_bruijn_two
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ordinal_disclosure"))
from packet_decoder_probe import model_numerators


def energy(tape):
    n=len(tape)
    period=next(p for p in range(1,n+1) if n%p==0 and all(tape[j]==tape[j%p] for j in range(n)))
    scale=Fraction(31,32)
    total=Fraction(0)
    table=[]
    doubled=tape+tape
    for j in range(1,n+1):
        cells=16**j
        q,r=divmod(n,cells)
        counts=Counter(tuple(doubled[i:i+j]) for i in range(n))
        integer=sum((k-q)*(k-q-1) for k in counts.values())+(cells-len(counts))*q*(q+1)
        direct=sum(k*k for k in counts.values())-r*(q+1)**2-(cells-r)*q*q
        assert integer==direct and integer>=0 and integer%2==0
        total+=Fraction(integer,2**j*n*n)
        table.append(integer)
        if cells>=n and len(counts)==period:
            total+=(Fraction(1,period)-Fraction(1,n))/2**j
            break
    return dict(length=n,least_period=period,numerators=table,exact_excess=str(scale*total))


if __name__=="__main__":
    nums=model_numerators(range(35,164))
    results={"balanced":energy(de_bruijn_two()),"locked":energy([0]*64),
             "genuine":[energy([nums[n+1]//256%16 for n in range(t,2*t)]) for t in (40,80)]}
    assert results["balanced"]["exact_excess"]=="0"
    assert all(Fraction(row["exact_excess"])>0 for row in results["genuine"]+[results["locked"]])
    print(json.dumps(results,indent=2))
