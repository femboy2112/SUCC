"""Exact deterministic finite receipt; --full returns all compressed-out records."""
import argparse,json,hashlib
from fractions import Fraction as F
import immunity as M

def encode(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,default=encode,sort_keys=True,separators=(",",":"))
def digest(x):return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()
def compact(x,key,full):
    a=x[key];x[key+"_sha256"]=digest(a)
    if not full:del x[key]

def build(full=False):
    rows,null,births=M.E.recover(322)
    banks=[M.cover(2,2,F(3,5)),M.cover(3,3,F(1,2))]
    shells=[];debts=[];transits=[];fibres=[];att=[]
    for bank,x,h in [(banks[0],64,1),(banks[1],192,-3)]:
        s=M.shell(rows,x,96,h,bank)
        for adaptive in (False,True):
            debts.append(M.far_ledger(s,bank,4,adaptive=adaptive))
        for n in (x,x+13,x+31):
            for r in (1,2,bank["L"]):transits.append(M.transit(rows,n,r,h,bank["q"]))
        birth=max((b for b in births if b["t"]<=x),key=lambda b:b["t"])
        fi=M.fibre(rows,birth,x,h,bank);compact(fi,"records",full);fibres.append(fi)
        # Native past Green compatibility on the common chart; masks settled at actual earlier stops.
        q=bank["q"];origin=(h*rows[x-1]["raw"])%1
        raw=[M.A.compatibility(origin-F(2*k+1,2*q)) for k in range(q)]
        total=sum(raw);prior=[a/total for a in raw];mask=set(bank["outer"])
        f=[F(int(k in mask)) for k in range(q)]
        learned1=set(s["records"][32]["pre_memory"]);learned2=set(s["records"][64]["pre_memory"])
        a=M.attention(prior,f,[(learned1,F(1,2)),(learned2,F(1)),(mask,F(1))])
        assert a["steps"][-1]["cold_readout"]==0
        assert a["cemetery_readout"]==a["original_readout"]
        a["learned_sizes"]=[len(learned1),len(learned2),len(mask)]
        for k in ("prior","live","cemetery_by_label","steps"):compact(a,k,full)
        att.append(a)
        compact(s,"records",full);shells.append(s)
    c=M.controls(banks[0])
    compact(c["lock"],"steps",full)
    for k in ("prior","live","cemetery_by_label"):compact(c["lock"],k,full)
    for bank in banks:
        compact(bank,"certificates",full)
        if not full:
            compact(bank,"outer",full);compact(bank,"inner",full)
        else:
            compact(bank,"outer",True);compact(bank,"inner",True)
    result=dict(scope="finite exact source control; no selected asymptotic estimate",
                clocks=322,births=len(births),native_birth_ledger_sha256=digest(births),
                native_carry_ledger_sha256=digest(rows),native_null_ledger_sha256=digest(null),
                banks=banks,shells=shells,debts=debts,transits=transits,
                fibres=fibres,attention=att,controls=c)
    if full:result.update(native_carry_ledger=rows,native_null_ledger=null,native_birth_ledger=births)
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");args=p.parse_args()
    print(dump(build(args.full)))
