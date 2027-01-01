"""Deterministic finite holdouts; explicit ordinary, reserve and designed sources."""
from fractions import Fraction as F
from collections import Counter
import random,json
from occupation import source_reserve,reserve_occupation,adaptive_gate,flux,zero_quotient_recharge,DC


def literal(h,n):
    x=h;g=F(1);rows=[];ends=[]
    for _ in range(n):
        while True:
            y=3*x+1;k=0
            while y%2==0:y//=2;k+=1
            rows.append((x,k,g));g*=F(2**k,3);x=y
            if k>1:break
        ends.append(x)
    return rows,ends,g


def check(h,n,b,c):
    z=source_reserve(h,n)
    hist=z["history"];m=reserve_occupation(hist,b,c)
    rows,ends,g=literal(h,n)
    assert hist["end"]==ends[-1] and m["next_weight"]==g
    deep=[(x,w) for x,k,w in rows if (x+1)%2**b==0 and (x+1)%3**c==0]
    imp=[(k-1,w) for x,k,w in rows if k>1 and (3*x+1)%2**b==0]
    assert m["deep_raw"]==len(deep) and m["deep_weight"]==sum(w for x,w in deep)
    assert m["weight"]==sum(w for x,k,w in rows)
    assert m["discharge_impulse_raw"]==sum(r for r,w in imp)
    assert m["charge_impulse"]*m["weight"]==sum(r*w for r,w in imp)
    assert z["executed_funded"]+z["executed_carry"]==len(rows)
    return z,m,adaptive_gate(hist),flux(hist)


def serial(z):
    return {k:str(v) if isinstance(v,F) else v for k,v in z.items()}


def main():
    count=Counter();funded=carried=J=0;unc=[]
    for h in range(8195,12290,2):
        if (h+1)%3==0:continue
        z,m,a,f=check(h,24,5,3)
        count["sources"]+=1;J+=m["J"]
        funded+=z["executed_funded"];carried+=z["executed_carry"]
        count["q_exhausted"]+=z["q_final"]==0
        count["endpoint_descended"]+=not a["endpoint_non_descent"]
        count["adaptive_gate"]+=a["adaptive_descent"]
        if a["endpoint_non_descent"]:unc.append(dict(h=h,end=z["history"]["end"]))
    designed=[]
    for seed in (99111,99112,99113,99114):
        h,_=DC.reference_lift(2,5,180,random.Random(seed))
        z,m,a,f=check(h,180,6,4)
        designed.append(dict(seed=seed,source_bits=h.bit_length(),h=str(h),
             initial_q_bits=z["initial_bits"],executed_funded=z["executed_funded"],
             executed_carry=z["executed_carry"],adaptive=serial(a),flux=serial(f)))
    recharge=[]
    for a in (2,4,8,10,12):
        z=zero_quotient_recharge(a)
        recharge.append(dict(a=a,L=z["L"],source_bits=z["source_bits"],initial_q=0,
                             next_rank=z["next_rank"]))
    contrast=[]
    for m in (8,16,32,64):
        h=2**(4*m)-1
        z,w,a,f=check(h,1,2*m,m)
        contrast.append(dict(m=m,h=str(h),J=w["J"],raw=str(w["raw_mass"]),
                             charge=str(w["charge_mass"]),deep_raw=w["deep_raw"]))
    controls=[]
    for h,n in ((1,16),(27,24),(16*3**8-3,16),(4*(6*8**140-1)-1,140)):
        z,m,a,f=check(h,n,5,3)
        controls.append(dict(h=str(h),n=n,initial_bits=z["initial_bits"],q_final=z["q_final"],
            executed_funded=z["executed_funded"],executed_carry=z["executed_carry"],
            funded=z["funded"],carry_precision=z["carry_precision"],
            adaptive=serial(a),flux=serial(f)))
    print(json.dumps(dict(ordinary=dict(counts=count,J=J,executed_funded=funded,
        executed_carry=carried,endpoint_non_descent=unc),designed=designed,
        zero_quotient_recharge=recharge,measure_contrast=contrast,controls=controls),
        indent=2,sort_keys=True))


if __name__=="__main__":main()
