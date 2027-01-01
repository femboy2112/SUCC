"""Distinct RO zero-origin, altered-force control. Pays every modification."""
import importlib.util,json,sys
from fractions import Fraction as F
from pathlib import Path
from observational_succ.talisman_selector_coercivity import interval_score,charge_bound
from observational_succ.talisman_chronological import epoch
from observational_succ.talisman_origin_rigidity import word_aperture,flat_source,raw_word
from observational_succ.talisman_transcendence import conductor_tower
p=Path(__file__).resolve().parent.parent/"principia_transversalitatis_originis"/"probe.py"
spec=importlib.util.spec_from_file_location("to_flat",p)
to=importlib.util.module_from_spec(spec);sys.modules[spec.name]=to;spec.loader.exec_module(to)
B,L,K=epoch(8);M=word_aperture(K);h=to.radix_depth(M)
T=conductor_tower(1200);target,history=flat_source(T,32,2*B+h)
tape=to.Digest("--full" in sys.argv,"modified_source");tape.add(target)
wrong=0;previous=0;phases=[];words=[]
for v in history:
    r=v.modified_force
    assert F(v.scaled,v.D)==16*previous+r
    previous=F(v.scaled,v.D)
    if r!=to.forcing(v.n):wrong+=1
    tape.add((v,T[v.n].increment))
    if B<=v.n<2*B:
        w=raw_word(v.n,v.D,v.scaled,M)
        phases.append(((v.scaled%v.D)<<48)//v.D);words.append(w.residue)
        tape.add(w)
lo=hi=F(0);pairs=0
for i in range(0,B,L):
    a,b,g=interval_score(phases[i:i+L],M);lo+=a;hi+=b
    w=words[i:i+L];pairs+=2*sum(w[k]==w[j] for k in range(L) for j in range(k+h+1,L))
    tape.add((i,g,a,b))
lo*=F(L,B);hi*=F(L,B);charge=F(M*pairs,B*L)
assert 0<wrong and charge<=charge_bound(hi,L,M)
print(json.dumps(dict(B=B,L=L,M=M,score_interval=[str(lo),str(hi)],charge=str(charge),
    wrong_force_steps=wrong,source_digest=tape.value()),indent=2),file=sys.stderr if "--full" in sys.argv else sys.stdout)
