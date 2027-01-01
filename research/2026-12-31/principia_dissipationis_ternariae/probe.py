"""Exact independent grounding / Gamma / reference replay receipt."""
import hashlib,json,random,sys
from collections import Counter
from fractions import Fraction as F
from observational_succ.talisman_ternary_dissipation import *
sys.set_int_max_str_digits(0)
TRIPLE=133554870028580552267027101660698150873
RETREAT=268932414164392776572772172233326412733
RECHARGE=1019891130781558844585109780060143145404810420035

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x
def enc(x):return json.dumps(cv(x),sort_keys=True,separators=(",",":"))
def run():
    groups={};stats=Counter();details=[]
    def rec(kind,data):
        a=groups.setdefault(kind,[0,hashlib.sha256()])
        a[0]+=1;a[1].update(hashlib.sha256(enc(data).encode()).digest())
    for y in range(-65,66,2):
        if y%3==0:
            assert grounding(y)["ground_mass"]==1;rec("ground_leaf",grounding(y));continue
        for d in range(1,5):
            M=3**d;a0=1 if y%3==2 else 2;mod=3**(d+1)
            hits=tuple(k for k in range(M) if (2**(a0+2*k)*y-1)%mod==0)
            A=depth_address(y,d);assert hits==(A["residue"],)
            rec("rank_lift",A);stats["rank_lifts"]+=1
        for w,d in ((3,3),(5,2)):
            T=finite_route(y,w,d);assert T["grounded"]+T["frontier_charge"]+T["unexpanded_charge"]==1
            assert T["frontier_charge"]<=T["ideal_survival_cap"]
            stats["expanded_inverse_edges"]+=len(T["edges"])
            rec("finite_ground",T)
    def trace(x,n,kind,detail=False):
        T=dissipation_trace(x,n);xs=[x];word=[];Q=[F(1)]
        for k in range(n):
            z=3*xs[-1]+1;a=0
            while z%2==0:a+=1;z//=2
            word.append(a);xs.append(z);Q.append(Q[-1]*F(2**a,3))
            p=T["packets"][k];assert (p["root"],p["charge"],p["letter"])==(z,Q[-2]/3,a)
        assert T["source_charge"]==Q[-1]*xs[-1]-x
        stats["traces"]+=1;stats["raw_arrows"]+=n;stats["assists"]+=len(T["assists"])
        stats["zero_shadows"]+=sum(S["zero"] for pair in T["shadows"] for S in pair)
        for t,pair in enumerate(T["shadows"]):
            for S in pair:
                z=-S["sign"];rows=[(t,z)];q=F(1)
                for k in range(t-1,-1,-1):
                    N=2**word[k]*z-1
                    if N%3:break
                    z=N//3;rows.append((k,z))
                assert rows==[(r["clock"],r["reference"]) for r in S["rows"]]
                for s,z in rows:
                    P=prod((F(3,2**(a+a%2)) for a in word[s:t]),start=F(1))
                    assert P==Q[s]/Q[t]*F(1,2**sum(a%2 for a in word[s:t]))
                status="origin" if rows[-1][0]==0 else "ground" if rows[-1][1]%3==0 else "parity_turn"
                assert status==S["stop"];stats["shadow_"+status]+=1
        for R in T["anchors"]:
            s=R["clock"];nactive=T["last_nonvacuum"]
            exact=sum((Q[t-1]/3*prod((F(3,2**(a+a%2)) for a in word[s:t]),start=F(1))
                       for t in range(s+1,nactive+1)),F(0))
            assert exact==R["packet_exposure"];stats["anchors"]+=1
        stats["reserve_shares"]+=sum(len(R["shares"]) for R in T["reserve"])
        stats["active_unlocked_shares"]+=sum(S["active"] and S["newly_unlocked"] for R in T["reserve"] for S in R["shares"])
        stats["steady_packets"]+=sum(p["steady"] for p in T["packets"])
        # Include all new projections, not copies of the already-authenticated inherited tree.
        rec(kind,{k:v for k,v in T.items() if k!="native"})
        if detail:
            details.append(dict(origin=x,n=n,charge=T["source_charge"],distinct_charge=T["distinct_source_charge"],
                                post_distinct=T["post_distinct_charge"],assists=T["assists"],
                                anchors=len(T["anchors"]),reserve_exposure=T["distinct_reserve_exposure"],
                                stops=Counter(S["stop"] for pair in T["shadows"] for S in pair)))
        return T
    for x,n in ((TRIPLE,10),(RETREAT,109),(RECHARGE,133),(837799,70),(1,12),(3,8)):
        trace(x,n,"discovery",True)
    for x in range(1,64,2):trace(x,16,"small_control")
    rng=random.Random(202612312359)
    for _ in range(40):trace(rng.getrandbits(128)|1,64,"fresh_holdout")
    for x,n in ((TRIPLE,10),(1,6),(18207,16)):
        Z=dissipation_zappa(x,n,6);stats["zappa_pairs"]+=len(Z["events"])
        rec("zappa",dict(weights=Z["weights"],spectra=Z["spectra"],events=Z["events"]))
    assert stats["shadow_ground"] and stats["shadow_parity_turn"] and stats["active_unlocked_shares"]
    print(enc(dict(stats=dict(stats),records=sum(v[0] for v in groups.values()),
                   categories={k:dict(count=v[0],sha256=v[1].hexdigest()) for k,v in groups.items()},details=details)))
if __name__=="__main__":run()
