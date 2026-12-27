"""Deterministic holdout: explicit ensembles and exact rational receipts."""
from collections import Counter
from fractions import Fraction as F
import json
from observer import D,native_history,native_cell,finite_law,conditional_tv,tail_witness


def literal_macro(h):
    x=h
    while True:
        v=3*x+1;a=0
        while v%2==0:v//=2;a+=1
        x=v
        if a>1:break
    y=x;c=0
    while (x+1)%3==0:x=(2*x-1)//3;c+=1
    b=0;v=y+1
    while v%2==0:v//=2;b+=1
    return x,D.Mark(a-1,b,c,(v//3**c)%6)


def independent_law(L,sigma,qs,depth):
    cnt=[Counter() for _ in range(depth+1)]
    for q in qs:
        x=(sigma+6*q)*2**L-1;w=()
        cnt[0][w]+=1
        for n in range(1,depth+1):
            x,m=literal_macro(x);w+=(m,);cnt[n][w]+=1
    out=[]
    for c in cnt:
        ds=[(k,D.cylinder(L,sigma,w)) for w,k in c.items()]
        out.append((len(c),sum(F(6,d["M"]) for _,d in ds),
                    1-sum(min(F(k,len(qs)),F(6,d["M"])) for k,d in ds)))
    return out


def serial(row):
    return {k:str(v) if isinstance(v,F) else v for k,v in row.items()}


def main():
    cohorts=[]
    for L,sigma,start,K,n in ((1,1,0,1024,8),(2,5,17003,1024,8),(7,1,108001,1024,8)):
        qs=range(start,start+K)
        rows=finite_law(L,sigma,qs,n)
        ref=independent_law(L,sigma,qs,n)
        assert [(z["words"],z["support_mass"],z["tv"]) for z in rows]==ref
        cohorts.append(dict(L=L,sigma=sigma,start=start,sources=K,rows=[serial(z) for z in rows]))
    ports=[]
    for h,n in ((1,16),(27,16),(16*3**12-3,16),(4*(6*8**24-1)-1,24)):
        f=native_history(h,n,verify=True)[-1]
        v,m=native_cell(f)
        ports.append(dict(h=str(h),depth=n,V=f["V"],H=f["H"],source_cell_residue=str(v),
            source_cell_modulus=str(m),binary_tv=str(conditional_tv(f,2*n,0)),
            ternary_tv=str(conditional_tv(f,0,16)),carry=str(f["C"])))
    tails=[]
    for n in (8,24,64):
        z=tail_witness(4*(6*8**n-1)-1,n,1)
        tails.append({k:str(z[k]) for k in ("h","depth","A","R","tail","required_tail","carry_ceiling")})
    # Sparse-tail mutation of a marginal control, not a Collatz history.
    def v2(n):
        return (n&-n).bit_length()-1
    sparse=[]
    for k in (8,12,16):
        n=2**k
        base=[1+v2(j) for j in range(1,n+1)]
        altered=[v+(j*j if j&(j-1)==0 else 0) for j,v in enumerate(base,1)]
        sparse.append(dict(n=n,changed=k+1,base_clipped_mean=str(F(sum(min(4,v) for v in base),n)),
            mutated_clipped_mean=str(F(sum(min(4,v) for v in altered),n)),
            base_mean=str(F(sum(base),n)),mutated_mean=str(F(sum(altered),n))))
    print(json.dumps(dict(cohorts=cohorts,ports=ports,tail_controls=tails,sparse_mutation=sparse),indent=2,sort_keys=True))


if __name__=="__main__":main()
