"""Fresh exact holdouts: literal executed clock versus marked Native Newton."""
from collections import Counter
from fractions import Fraction as F
import hashlib,json,random
from tail_debt import R,actual_history,witness,joint_deep_census,residue_census,local_residue,reference_lift


def literal(h,n):
    x=h;blocks=[];labels=[];states=[];ends=[]
    for _ in range(n):
        ell=0
        while True:
            states.append(x);y=3*x+1;k=0
            while y%2==0:y//=2;k+=1
            x=y;labels.append(k);ell+=1
            if k>1:break
        blocks.append((ell,k-1));ends.append(x)
    return x,blocks,labels,states,ends


def check(h,n,b):
    z=actual_history(h,n);x,blocks,labels,states,ends=literal(h,n)
    assert z["end"]==x and z["J"]==len(labels)
    assert [(a["ell"],a["r"]) for a in z["rows"]]==blocks
    assert [a["end"] for a in z["rows"]]==ends
    w=witness(z)
    assert w["tail"]==sum(all(v==1 for v in labels[i:i+4]) for i in range(max(0,len(labels)-3)))
    got=residue_census(blocks,b)
    cnt=Counter();unknown=0
    for i,x in enumerate(states):
        v=local_residue(labels[i:i+b-1],b)
        if v is None:unknown+=1
        else:
            assert v==x%2**b
            cnt[v]+=1
    assert (got["counts"],got["unknown"])==(dict(cnt),unknown)
    deep=joint_deep_census(z,b,4)
    assert deep["binary"]==sum((x+1)%2**b==0 for x in states)
    assert deep["joint"]==sum((x+1)%2**b==0 and (x+1)%81==0 for x in states)
    return z,w,got,deep


def serial(z):
    return {k:str(v) if isinstance(v,F) else v for k,v in z.items()}


def main():
    counts=Counter();total_time=0;small_tail=0;uncertified=[];non_descent=[]
    for h in range(4097,8194,2):
        if (h+1)%3==0:continue
        z,w,_,_=check(h,24,6)
        counts["sources"]+=1
        counts["endpoint_descended"]+=z["end"]<h
        counts["exact_descent_certificate"]+=w["exact_descent_certificate"]
        counts["endpoint_non_descent"]+=w["endpoint_non_descent"]
        counts["distinct_arrivals"]+=z["distinct_arrivals"]
        if not w["exact_descent_certificate"]:uncertified.append(dict(h=h,end=z["end"]))
        if w["endpoint_non_descent"]:non_descent.append(dict(h=h,end=z["end"]))
        total_time+=z["J"];small_tail+=w["tail"]
    cohorts=[]
    for seed in (79001,79002,79003,79004,79005,79006):
        h,f=reference_lift(3,1,160,random.Random(seed))
        z,w,got,deep=check(h,160,8)
        assert z["rows"][-1]["carry"]==f["C"]
        cohorts.append(dict(seed=seed,source_bits=h.bit_length(),h=str(h),end=str(z["end"]),
          J=z["J"],R=z["R"],distinct=z["distinct_arrivals"],witness=serial(w),
          residue_unknown=got["unknown"],minus=deep["binary"],joint=deep["joint"]))
    long=[]
    for n in (8,24,64,140,200):
        h=4*(6*8**n-1)-1
        z,w,got,deep=check(h,n,6)
        assert z["end"]>=h and z["J"]==2*n
        long.append(dict(n=n,h=str(h),actual_end=str(z["end"]),witness=serial(w)))
    controls=[]
    for h,n in ((1,24),(27,24),(16*3**12-3,24),(2**128-1,12)):
        z,w,got,deep=check(h,n,8)
        controls.append(dict(h=str(h),n=n,V=z["rows"][-1]["V"],H=z["rows"][-1]["H"],
            J=z["J"],next_a=z["rows"][-1]["next_a"],A_out=z["A_out"],
            S=z["rows"][-1]["S"],end=str(z["end"]),witness=serial(w),
            residue_unknown=got["unknown"],minus=deep["binary"],joint=deep["joint"]))
    print(json.dumps(dict(ordinary_holdout=dict(counts=counts,total_odd_steps=total_time,tail4=small_tail,
                 uncertified=uncertified,endpoint_non_descent=non_descent),
             reference_designed_lifts=cohorts,expanding_controls=long,controls=controls),indent=2,sort_keys=True))


if __name__=="__main__":main()
