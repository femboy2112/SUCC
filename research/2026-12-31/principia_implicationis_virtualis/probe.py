"""IV: complete exact four-slot ordered chart bank plus native holdouts."""
from dataclasses import asdict,is_dataclass
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import base64,gzip,hashlib,json,sys
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT))
from observational_succ.virtual_implication import *

HERE=Path(__file__).resolve().parent

def encode(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    if is_dataclass(x):return asdict(x)
    raise TypeError(type(x))

def payload():
    census=[];summary=[];cs={}
    counts=Counter()
    for q in range(5):
        charts=all_charts(q)
        cs[q]=charts
        subtotal=Counter()
        for i,A in enumerate(charts):
            for j,B in enumerate(charts):
                z=interaction(A,B)
                op=bool(z["operator_rank"]);actual=bool(any(z["c"]))
                blind=z["jointly_blind_output"]
                subtotal["pairs"]+=1
                subtotal["nonzero_operator"]+=op
                subtotal["nonzero_source"]+=actual
                subtotal["blind_source"]+=blind
                subtotal["operator_nonzero_source_zero"]+=op and not actual
                subtotal["one_way_nonzero"]+=op and sum(z["directional"])==1
                subtotal["two_way_nonzero"]+=op and all(z["directional"])
                subtotal["rank_saturated"]+=z["operator_rank"]==z["rank_upper"]
                subtotal["nonzero_square"]+=any(any(v) for v in z["C2"])
                subtotal["fixed_blind_dimension_positive"]+=bool(z["fixed"]["basis"])
                subtotal["blind_but_fixed_output_known"]+=blind and not z["fixed_rank"]
                if actual:subtotal["first_moment_"+str(z["first_moment"])]+=1
                # Full operator columns, lifts, basis, missed-contact countermodels,
                # all directional and source values kept except repeated chart
                # matrices (losslessly joined via q,i,j).
                row={k:v for k,v in z.items() if k not in ("A","B")}
                row.update(q=q,A_index=i,B_index=j)
                if actual:
                    row["contacts_holdout"]=tuple((n,force(z["c"],n)) for n in (61,137,503))
                    assert sum(y==0 for n,y in row["contacts_holdout"])<=len(z["pivcup"])-q-1
                census.append(row)
        counts.update(subtotal);summary.append(dict(q=q,charts=len(charts),counts=dict(subtotal)))
    # Marked holdouts, different cases (one-way, jointly blind, same pivots,
    # higher-order, known affine offset, nonzero square, zero source response).
    configs=[
        ("original",((0,1),(0,)),((1,2),(1,)),5,8,16,8,0),
        ("blind",((2,3),(2,)),((2,3),(3,)),5,8,16,8,0),
        ("commute",((0,1,2),(0,)),((0,2,3),(0,)),13,8,256,8,0),
        ("q2",((0,1,2),(0,1)),((1,2,3),(1,2)),13,8,256,8,0),
        ("q3-residual",((0,1,2),(0,2)),((1,2,3),(1,3)),43,12,256,6,1),
        ("known-affine",((0,1,2,3),(0,1,2)),((0,1,2,3),(0,1,3)),43,12,256,6,1),
        ("rank2",((0,1,2),(0,1)),((0,2,3),(2,3)),71,8,4096,8,0),
        ("zero-source",((0,1),(0,)),((0,1,2,3),(1,)),71,8,4096,8,0)]
    atlases=[]
    for name,A,B,start,N,M,cell,lag in configs:
        a,b=chart(*A),chart(*B)
        z=order_atlas(a,b,start,N,M,cell,lag)
        atlases.append(dict(name=name,atlas=z))
    # Exact sign-reversal on the same marked domain (no change to source).
    a,b=chart(*configs[0][1]),chart(*configs[0][2])
    rev=order_atlas(b,a,*configs[0][3:])
    assert rev["net"]==tuple(-x for x in atlases[0]["atlas"]["net"])
    assert rev["variation"]==atlases[0]["atlas"]["variation"]
    atlases.append(dict(name="original reversed",atlas=rev))
    echo=[]
    for named in atlases:
        a=named["atlas"]["interaction"]["c"]
        if not any(a):continue
        z=residual_bound(a)
        for B in (257,1024,4099):
            for k in (1,B):
                for C in (2,4):
                    if 8*B-7>=z["x0"]:
                        echo.append(dict(name=named["name"],receipt=residual_echo(a,B,C,k)))
    controls=[]
    a,b=chart(*configs[0][1]),chart(*configs[0][2])
    for name,fn in (
        ("wrong pivot",lambda:chart((0,1),(2,))),
        ("mutated projection",lambda:interaction(dict(a,P=I),b)),
        ("different boundary",lambda:interaction(a,chart((0,1),()))),
        ("unpaid contact bank",lambda:contact_basis(((0,0,1,-1),),())),
        ("duplicate contact",lambda:contact_basis(((0,0,1,-1),),(2,2)))):
        try:fn()
        except ValueError as e:controls.append((name,str(e)))
        else:raise AssertionError(name)
    rows=[r for a in atlases for r in a["atlas"]["rows"]]
    pairs=[r for a in atlases for r in a["atlas"]["pairs"]]
    counts.update(dict(atlases=len(atlases),clock_rows=len(rows),marked_pairs=len(pairs),
                       order_seam_rows=sum(r["order_seam"] for r in rows),
                       restoration_nonzero=sum(c[2]!=0 for r in rows for c in r["restoration"].values()),
                       no_shell_change_nonzero_gap=sum(not any(r["order"]) and r["gap"]["AB"]!=r["gap"]["BA"] for r in pairs),
                       shell_change_pairs=sum(bool(any(r["order"])) for r in pairs),
                       echo_probes=len(echo),rail_journals=sum(len(a["atlas"]["rails"]) for a in atlases),
                       rejected_controls=len(controls)))
    return dict(counts=dict(counts),by_q=summary,chart_tables=cs,census=census,atlases=atlases,
                echoes=echo,controls=controls)

def raw_bytes(p):return (json.dumps(p,default=encode,sort_keys=True,separators=(",",":"))+"\n").encode()

if __name__=="__main__":
    p=payload();raw=raw_bytes(p);gz=gzip.compress(raw,mtime=0)
    b64=base64.b64encode(gz).decode();parts=[b64[i:i+64000] for i in range(0,len(b64),64000)]
    sha=lambda x:hashlib.sha256(x).hexdigest()
    receipt=dict(counts=p["counts"],by_q=p["by_q"],raw_bytes=len(raw),raw_sha256=sha(raw),
                 gzip_bytes=len(gz),gzip_sha256=sha(gz),parts=len(parts))
    if "--write" in sys.argv:
        for x in HERE.glob("carry.b64.part-*"):x.unlink()
        for i,x in enumerate(parts):(HERE/f"carry.b64.part-{i:03}").write_text(x+"\n")
        (HERE/"RECEIPT.json").write_text(json.dumps(receipt,sort_keys=True,indent=2)+"\n")
    else:
        replay=gzip.decompress(base64.b64decode("".join(x.read_text().strip()
                                    for x in sorted(HERE.glob("carry.b64.part-*")))))
        assert replay==raw and receipt==json.loads((HERE/"RECEIPT.json").read_text())
    print(json.dumps(receipt,sort_keys=True,indent=2))
