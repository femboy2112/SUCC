"""Deterministic exact finite probes; no finite stopping inference."""
import json
from fractions import Fraction as F
from itertools import combinations
from random import Random
import sustentatio as s

def run():
    rng=Random(0x53563133);counts={};examples={}
    def count(k):counts[k]=counts.get(k,0)+1
    # All compositions at fixed valuation ranks, independently enumerated.
    for V in range(1,15):
        for n in range(1,V+1):
            k=s.sharp_width(V,n);seen=set()
            for cuts in combinations(range(1,V),n-1):
                w=tuple(b-a for a,b in zip((0,)+cuts,cuts+(V,)))
                m=s.GT.mark(w);r=m.C%2**k
                assert r not in seen;seen.add(r)
                assert s.typed_decode(V,n,r)==(m,w)
                count("typed_full_carry_words")
            if k:
                a=(1,)*(n-2)+(V-n,2)
                b=(1,)*(n-2)+(V-n+1,1)
                ma,mb=s.GT.mark(a),s.GT.mark(b)
                assert ma.C!=mb.C and (ma.C-mb.C)%2**(k-1)==0 and (ma.C-mb.C)%2**k
                count("sharp_width_witnesses")
    # Actual source forcing chronology; first births independently scan actual exact lanes.
    for p in (11,13):
        for k in range(1,5):
            j=s.first_birth(p,k);M=p**k
            assert all(sum(s.CC.poles(i)).denominator%M for i in range(1,j))
            assert sum(s.CC.poles(j)).denominator%M==0
            count("exact_first_births")
            examples[f"birth_{p}^{k}"]=j
    for row in s.CC.talisman_rows(256):
        n=row[0];p11,p13,odd=s.birth_port(row)
        for v in (-5*n,5*n,rng.randrange(-5*n,5*n+1)):
            r=s.DB.masked_seam(v,5*n,row,odd,4);assert r["decoded"]==v
            count("born_signed_apertures")
        count("born_rows")
    # Actual signed seeds, including root, negative cycles, and fresh holdouts.
    seeds=[1,5,7,27,41,-1,-5,-17]+[rng.choice((-1,1))*(2*rng.randrange(1,25000)+1) for _ in range(64)]
    for x in seeds:
        n=rng.randrange(3,11);e=s.from_seed(x,n);raw=s.raw_budget(e)
        assert raw["B"][-1]-raw["F"][-1]==s.ratio_receipt(e)["d"]
        count("signed_literal_histories")
        for j in range(2,n+1):
            t=s.ratio_receipt(e,j-2,j);assert t["word"]==e.word[j-2:j]
            count("signed_segment_ratios")
        # Start/stop unit floor correctly; root-free actual segment, never infer global fate.
        start=1 if x>0 and x%3==0 else 0
        end=n
        if x>0:
            while end>start and 1 in e.states[start:end+1]:end-=1
        if end>start:
            r=s.rational_floor(e,start,end)
            assert r["lower_debt"]<=r["d"]
            count("rootfree_floor_receipts")
            if "distinct_cap" in r:count("distinct_occupation_receipts")
        if x in seeds[:8] or rng.randrange(3)==0:
            shape,rho=rng.choice((F(1,2),F(1),F(3,2))),rng.choice((F(0),F(1,3),F(1)))
            g=s.gamma_budget(e,shape,rho)
            assert g["raw"]["C"]==raw["C"]
            count("gamma_full_budget_inverses")
            p=s.port_event(e);assert p["ports"][-1]["C"]==e.C
            count("aligned_source_port_histories")
            counts["aligned_source_port_turns"]=counts.get("aligned_source_port_turns",0)+n
    # Explicit floor-Gamma probes on rootless unit/sign-aligned actual tails.
    for x in (41,31,63*2+1,-1,-5,-17):
        e=s.from_seed(x,6)
        if x>0 and (x%3==0 or 1 in e.states):continue
        for shape,rho in ((F(1,2),F(1,3)),(F(1),F(1)),(F(2,3),F(1))):
            z=s.gamma_floor(e,shape,rho)
            assert all(a>=b for a,b in zip(z["filtered"]["B"],z["filtered_B_lower"]))
            count("gamma_floor_envelopes")
    # Null/hostile controls; zero net cost aliases, reserve smoothing, and root-energy trap.
    e=s.D.event((3,1,1),0);g=s.gamma_budget(e,1,1)
    assert (g["raw_reserve"],g["gamma_reserve"])==(5,0)
    examples["hidden_prefix_bankruptcy"]={"word":e.word,"states":e.states,"d":g["raw"]["d"],
                                           "raw_R":g["raw_reserve"],"gamma_R":str(g["gamma_reserve"])}
    e=s.D.event((1,3),-2);f=s.D.event((2,2),-2)
    a=s.gamma_budget(e,1,1);b=s.gamma_budget(f,1,1)
    assert a["raw"]["d"][-1]==b["raw"]["d"][-1]==0 and a["raw"]["T"][-1]==10 and b["raw"]["T"][-1]==0
    assert a["mixed"][-1]==5
    examples["zero_net_alias"]={"C":e.C,"rootword_C":f.C,"T":a["raw"]["T"],"mixed":list(map(str,a["mixed"]))}
    # Long nonroot finite prefix at zero cost: starting height is essential.
    e=s.D.event((2,)*20,1);g=s.gamma_budget(e)
    assert min(e.states)>1 and g["raw"]["T"][-1]==0
    examples["arbitrarily_long_zero_cost_nonroot_prefix"]={"states":[e.states[0],e.states[-1]],"n":e.n,"T":0}
    # Root hit does not imply bounded undiscounted Gamma energy.
    e=s.from_seed(5,12);g=s.gamma_budget(e,1,1)
    assert e.states[1:]==(1,)*12 and g["raw"]["T"][-1]==10 and g["gamma_energy"]==1200
    examples["undiscounted_root_energy"]={"T":10,"energy":str(g["gamma_energy"]),"n":12}
    # Fibonacci block identity and complete carry held out on varied words.
    for w in ((2,),(1,),(3,1),(2,4),(8,16)):
        tape=s.fibonacci_budget(w,5,q=-1)
        for a,b in zip(tape,tape[1:]):
            assert b["B"]+a["d"]==5*a["event"].n
            count("fibonacci_budget_steps")
        if w==(2,):examples["fibonacci_root_substitution"]=[{"n":t["event"].n,"V":t["event"].V,"C":t["event"].C,"B":t["B"]} for t in tape]
    cover=s.root_cover();L=max(cover[x][0] for x in range(1,1001,2))
    assert len(cover)==817 and L==65 and F(1001,751)**500>2**207
    examples["root_cover"]={"nodes":len(cover),"seeds":500,"max_seed_turns":L,"strict_lower_rate":"207/100"}
    # Check the entire rank certificate and every seed's ordered carry independently.
    for x in range(1,1001,2):
        u=x;w=[];xs=[x]
        while u!=1:
            r,a,y=cover[u];assert (3*u+1)==(2**a)*y and cover[y][0]==r-1
            w.append(a);xs.append(y);u=y
        assert len(w)==cover[x][0]
        m=s.GT.mark(w);assert m.P==m.H*x+m.C
        assert s.D.signed_trace(x,len(w))==(tuple(w),tuple(xs))
        count("finite_root_cover_seeds")
    for j in range(12):
        w=tuple(rng.randrange(1,7) for _ in range(8))
        e=s.D.event(w,1001+j)
        g=s.gamma_calibrated(e,cover,shape=F(1,2),rho=rng.choice((F(1,3),F(1))))
        assert min(e.states)>=1001
        count("calibrated_gamma_floors")
    w=(2,)
    while len(w)<L+45:w=s.C.sigma(w)
    for n in (L+9,L+25,L+40):
        for q in (0,1,-1):
            e=s.D.event(w[:n],q);z=s.fibonacci_horizon(e,cover)
            assert abs(e.states[0])>=z["lower"]
            count("fibonacci_exponential_height")
    examples["fibonacci_height_example"]={"n":e.n,"usable":z["usable"],"source":e.states[0],"lower":str(z["lower"])}
    # Charged alias retained from sister, never identify 11/13 phase as full carry.
    for w in ((8,128),(128,8)):
        e=s.D.event(w,-1);p=s.port_event(e);assert p["ports"][-1]["C"]==e.C
        count("reciprocal_alias_full_ports")
    return {"counts":counts,"examples":examples,"seed":hex(0x53563133),"scope":"finite exact checks, all-period bounds proved separately; no global stopping or physical budget assertion"}

if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
