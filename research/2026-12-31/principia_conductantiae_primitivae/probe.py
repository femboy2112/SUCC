"""Independent exact replay of local minima, paid chronology and hostile scale."""
import json,hashlib,random,sys
from collections import Counter
from fractions import Fraction as F
from observational_succ.talisman_primitive_conductance import *
sys.set_int_max_str_digits(0)
TRIPLE=133554870028580552267027101660698150873
RETREAT=268932414164392776572772172233326412733
RECHARGE=1019891130781558844585109780060143145404810420035

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [cv(v) for v in x]
    return x
def enc(x):return json.dumps(cv(x),sort_keys=True,separators=(",",":"))
def raw(x,n):
    xs=[x];w=[];Q=[F(1)]
    for _ in range(n):
        z=3*x+1;a=0
        while z%2==0:z//=2;a+=1
        w.append(a);xs.append(z);Q.append(Q[-1]*F(2**a,3));x=z
    return xs,w,Q
def strip(n):
    p=h=0
    while n%2==0:n//=2;p+=1
    while n%3==0:n//=3;h+=1
    return p,h,n
def run():
    groups={};stats=Counter();details=[]
    def rec(kind,data):
        a=groups.setdefault(kind,[0,hashlib.sha256()])
        a[0]+=1;a[1].update(hashlib.sha256(enc(data).encode()).digest())
    def trace(x,n,kind,detail=False):
        T=conductance_trace(x,n);xs,w,Q=raw(x,n)
        stats["traces"]+=1;stats["raw_arrows"]+=n;stats["live_events"]+=len(T["events"])
        stats["links"]+=len(T["links"]);stats["net_recharges"]+=sum(L["net_recharge"] for L in T["links"])
        for E in T["events"]:
            k=E["clock"];R=E["form"];a=w[k]
            eta=-1 if xs[k]%3==1 else 1;sig=1 if a%2 else -1
            p,h,u=strip(xs[k]+eta);pp,hh,v=strip(xs[k+1]+sig)
            assert (p,h,pp,hh)==(R["old_p"],R["old_h"],R["new_p"],R["new_h"])
            assert (u,v)==(E["arrow"]["primitive_before"],E["arrow"]["primitive_after"])
            assert R["toll_factor"]==2**(a+pp-p)*3**(hh-h-1)
            assert u+R["signed_offset"]==R["toll_factor"]*v
            M=E["chronological_minimum"];origin=M["minimum_origin"]
            xs0,w0,Q0=raw(origin,k+1);assert w0==w[:k+1] and xs0[k]==M["minimum_arrow"]["source"]
            assert strip(xs0[k]+eta)[2]==M["minimum_input"]
            assert origin<=x
            if x<2**(sum(w[:k])+1):
                assert origin==x and M["minimum_input"]==u
                stats["saturated"]+=1
            # For small minima independently scan primitive output values.
            if M["minimum_output"]<=2000:
                valid=[]
                for vv in range(1,M["minimum_output"]+1):
                    if gcd(vv,6)!=1:continue
                    xx=2**p*3**h*(R["toll_factor"]*vv-R["signed_offset"])-eta
                    z=F(xx)
                    for b in reversed(w[:k]):z=(2**b*z-1)/3
                    if z.denominator==1 and z>0 and z.numerator%2:valid.append(vv)
                assert valid==[M["minimum_output"]];stats["brute_minimum"]+=1
            for S in E["shares"]:
                s,t=S["anchor"],S["landing"]
                path=prod((F(3,2**(b+b%2)) for b in w[s:t]),start=F(1))
                assert S["charge"]==Q[t-1]/3*path
                assert S["charge"]>=S["floor"];stats["newly_unlocked"]+=1
        W=conductance_window(T,0,n);assert W["positive_gross"]>=W["minimum_positive_gross"]
        rec(kind,{k:v for k,v in T.items() if k!="native"})
        if detail:details.append(dict(origin=x,n=n,events=T["events"],links=T["links"],window=W))
        return T
    for x,n in ((4017,3),(1041,3),(TRIPLE,10),(RETREAT,109),(RECHARGE,133),(837799,70),(1,8)):
        trace(x,n,"discovery",True)
    for k in (0,1,3,8,17):
        a=4+18*k;x=(55*2**a-1)//3;origin=(32*x-7)//9
        trace(origin,3,"hostile_scale",True)
    rng=random.Random(202612312220)
    for _ in range(40):trace(rng.getrandbits(128)|1,64,"fresh_holdout")
    # Fresh genuine resonance constructions with paid history obtained
    # by independently choosing admissible positive non-ground predecessors.
    for _ in range(24):
        h=rng.choice((1,2,3));eta=rng.choice(SIGNS);lam=1 if eta==1 else 2
        a=lam+rng.choice((1,2,4))*3**h;pp=rng.choice((1,2,3));r=rng.choice((1,2,3))
        v=rng.choice((1,5,7,11,13,17));sig=1 if a%2 else -1
        y=2**pp*3**(h+1+r)*v-sig;x=(2**a*y-1)//3
        assert 3*x+1==2**a*y
        origin=x
        for j in range(h+1):
            b0=1 if origin%3==2 else 2
            for k in range(3):
                z=(2**(b0+2*k)*origin-1)//3
                if z%3 or j==h:
                    origin=z;break
        trace(origin,h+2,"fresh_constructed")
    for h in (1,2,3):
        for r in (1,2,3):
            a=2+3**h;y=2*3**(h+1+r)-1;x=(2**a*y-1)//3
            origin=x
            for j in range(h+r):
                b0=1 if origin%3==2 else 2
                for k in range(3):
                    z=(2**(b0+2*k)*origin-1)//3
                    if z%3 or j==h+r-1:
                        origin=z;break
            T=trace(origin,h+r+1,"sharp_depth")
            E=T["events"][-1];assert E["paid_extra"]==r
            assert E["arrow"]["toll"]==sharp_toll(h,r);stats["sharp_depth_attained"]+=1
    for x,n in ((TRIPLE,10),(1,6),(18207,16)):
        Z=conductance_zappa(x,n,6);stats["zappa_pairs"]+=len(Z["events"])
        rec("zappa",dict(weights=Z["weights"],spectra=Z["spectra"],events=Z["events"]))
    assert stats["live_events"] and stats["net_recharges"] and stats["saturated"]
    print(enc(dict(stats=dict(stats),records=sum(v[0] for v in groups.values()),
                   categories={k:dict(count=v[0],sha256=v[1].hexdigest()) for k,v in groups.items()},details=details)))
if __name__=="__main__":run()
