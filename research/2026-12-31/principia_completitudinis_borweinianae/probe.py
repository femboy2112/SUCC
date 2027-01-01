"""Origin-only construction receipts, with separately labeled post-checks."""
from hashlib import sha256
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
from observational_succ import talisman_terminal_borwein as air
from observational_succ.talisman_origin_geodesic import budget_tape

def isolated(x,clock,nodes,method="reverse"):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"carrier.py";shutil.copyfile(air.__file__,p)
        r=subprocess.run([sys.executable,"-I","-S",str(p)],cwd=d,
            input=json.dumps(dict(x=x,max_clock=clock,max_nodes=nodes,method=method)),
            text=True,capture_output=True,check=True)
        return r.stdout

def summary(r):
    c=r["certificate"]
    return dict(origin=r["origin"],method=r["method"],status=r["status"],attempts=r["attempts"],
                gamma=c["gamma"] if c else None,word=c["word"] if c else None,
                n=c["n"] if c else None,A=c["A"] if c else None,
                exps=c["exps"] if c else None,
                first_exhaustion=c["first_exhaustion"] if c else None)

def receipt():
    cohort=[air.construct(x,45,100000) for x in range(1,64,2)]
    # Freeze a logically isolated source-only receipt BEFORE native checks.
    raw=isolated(27,45,100000)
    cert=json.loads(raw)["certificate"]
    native=budget_tape(27,cert["n"])
    post_check=dict(sha256=sha256(raw.encode()).hexdigest(),
        native_word=list(native["pressure"]["native"]["gamma"]["word"])==cert["word"],
        native_first_stop=native["first_stop"],native_first_exhaustion=native["first_exhaustion"],
        native_budget_match=all(str(a["B"])==b["B"] for a,b in zip(native["states"],cert["states"])))
    assert post_check["native_word"] and post_check["native_budget_match"]
    return dict(scope="finite origin-only carrier search; native post-check separate",
        common_limits=dict(clock=45,nodes_per_candidate=100000),
        cohort=[summary(r) for r in cohort],
        isolated_27_post_check=post_check,
        pure_reverse_97=summary(air.construct(97,45,250000)),
        hard_reverse_871=summary(air.construct(871,72,1000,"reverse")),
        low_871=summary(air.construct(871,72,1000,"low")),
        finite_no_hit=summary(air.construct(27,2)),
        cap_mutant=summary(air.construct(27,45,1)),
        padding=dict(raw=air.carrier_spectrum(2,6).get(19),
                     first_hit=air.terminal_catalog(2,6).get(5)),
        catalog=[dict(n=n,A=A,origins=air.terminal_catalog(n,A))
                 for n in range(4) for A in range(13) if air.terminal_catalog(n,A)])

if __name__=="__main__":
    args=sys.argv[1:]
    if args==["--27"]:
        sys.stdout.write(isolated(27,45,100000))
    elif args==["--97"]:
        sys.stdout.write(isolated(97,45,250000))
    elif args==["--871"]:
        sys.stdout.write(isolated(871,72,1000,"low"))
    else:print(json.dumps(receipt(),default=str,sort_keys=True,separators=(",",":")))
