"""Deterministic exact finite probes; external fine mixing theorem not numerically 'proven'."""
import json
from itertools import combinations
from random import Random
from fractions import Fraction as F
import reciproca_entropy as e

def run():
    rng=Random(0x45523133);counts={};examples={}
    def count(k):counts[k]=counts.get(k,0)+1
    ls=e.laws(8);rows=e.entropy_rows(ls);records=[]
    for i,law in enumerate(ls):
        assert law.verify()
        if i:
            prev=ls[i-1];osc=e.oscillation(prev,law)
            assert osc>0
            assert rows[i]["D"][0]>rows[i-1]["D"][1]
            # Fine increments nondecreasing (finite rigorously enclosed checks)
            if i>1:assert rows[i]["h"][0]>rows[i-1]["h"][1]
            assert rows[i]["h"][1]<e.log2_enclosure(3)[0]
            count("certified_entropy_depths")
            p1=sum((law.p(r) for r in range(1,3**i,3)),F())
            assert p1==F(1,3)
            count("projected_parity_depths")
        else:osc=F()
        if 1<=i<=4:
            assert law==e.direct_next(ls[i-1]);count("independent_resolvent_depths")
        records.append(dict(n=i,hash=law.hash(),den_bits=law.den.bit_length(),H=list(map(str,rows[i]["H"])),
            h=list(map(str,rows[i]["h"])),D=list(map(str,rows[i]["D"])),hidden=list(map(str,rows[i]["hidden"])),
            osc_numerator_bits=osc.numerator.bit_length(),osc_denominator_bits=osc.denominator.bit_length(),
            osc_interval=[str(F(osc.numerator*10**9//osc.denominator,10**9)),str(F((osc.numerator*10**9+osc.denominator-1)//osc.denominator,10**9))]))
    assert ls[1].p(1)==F(1,3) and ls[1].p(2)==F(2,3)
    # Independent enumeration of rank fibers, no collapse of equal residue carries.
    for n in range(1,6):
        cap=14;dp=e.rank_fibres(n,cap);observed={}
        for V in range(n,cap+1):
            for cuts in combinations(range(1,V),n-1):
                w=tuple(b-a for a,b in zip((0,)+cuts,cuts+(V,)))
                m=e.GT.mark(w);r=m.C*pow(2,-V,3**n)%3**n
                observed[V,r]=observed.get((V,r),0)+1
                count("rank_fiber_words")
        assert dp==observed
        count("rank_fiber_depths")
    # Literal finite binary cylinder counts with unbounded-tail exclusion explicitly marked.
    cap=10;n=3;obs={}
    for x in range(1,2**(cap+1),2):
        w,xs=e.D.signed_trace(x,n);V=sum(w)
        if V<=cap:obs[w]=obs.get(w,0)+1
        count("literal_binary_sources")
    expected=0
    for V in range(n,cap+1):
        for cuts in combinations(range(1,V),n-1):
            w=tuple(b-a for a,b in zip((0,)+cuts,cuts+(V,)))
            assert obs[w]==2**(cap-V)
            expected+=obs[w];count("literal_cylinder_words")
    assert expected==sum(obs.values())
    examples["finite_cylinder_mass"]={"selected":expected,"all":2**cap}
    # Marked actual signed histories + conditional posterior and Talisman count masks.
    for j in range(40):
        x=(2*rng.randrange(1,10000)+1)*rng.choice((-1,1))
        n=rng.randrange(1,6);ev=e.SV.from_seed(x,n)
        z=e.posterior(ev,ls[n],with_ports=j<16)
        assert z["posterior"]*z["probability"]==z["mass"]
        assert z["rank_posterior"]==F(1,z["fiber_count"])
        assert e.recent_series(tuple(reversed(ev.word)))==F(ev.C,2**ev.V)
        c=e.real_ternary_coupling(ev.word)
        assert c["ratio"]==F(3**n,2**ev.V)
        count("literal_signed_posterior_histories")
        if j<16:
            assert z["ports"]["ports"][-1]["C"]==ev.C
            assert z["probability_ports"]["law_count"]==ls[n].counts[z["residue"]]
            count("complete_talisman_posterior_ports")
        if j<12:
            g=e.SV.gamma_budget(ev,shape=F(1,2),rho=F(3,4))
            assert g["raw"]["C"][-1]==ev.C
            count("marked_budget_gamma_tapes")
        if j<24:
            f=e.reciprocal_gamma(ev.word);assert f["raw"][-1]==F(ev.C,2**ev.V)
            # 1/3 is a real discount but not a 3-adic infinite discount at shape 1.
            bad=e.reciprocal_gamma(ev.word,1,F(1,3))
            assert all(e.vp(c*bad["raw"][1],3)==-i for i,c in enumerate(bad["coefficients"]))
            count("reciprocal_gamma_tapes")
    a=e.posterior(e.D.event((1,7),-2),ls[2]);b=e.posterior(e.D.event((7,1),-2),ls[2])
    assert a["residue"]==b["residue"]==8 and a["V"]==b["V"] and a["C"]!=b["C"]
    assert a["rank_posterior"]==b["rank_posterior"]==F(1,2)
    examples["rank_endpoint_alias"]={"words":[a["event"].word,b["event"].word],"C":[a["C"],b["C"]],
        "V":a["V"],"residue":8,"rank_posterior":str(a["rank_posterior"]),"posterior":str(a["posterior"])}
    # Actual rational entropy log tokens and rigorous interval comparisons.
    for shape,rho in ((F(1,2),F(1,3)),(F(1),F(1)),(F(2,3),F(3,4))):
        z=e.entropy_gamma(ls,shape,rho);f=e.formal_entropy_gamma(ls[:6],shape,rho)
        assert z["ramp"][-1]>=8 and f["raw"]
        count("entropy_gamma_exact_log_lane_inverses")
    for N in (6,12,20,28):
        for u in (F(3,2),F(2),F(5)):
            y=e.stopped_products(N,u);assert y["P"]<=1/u
            count("tilted_stopped_barrier_probes")
    # Finite mean vs signed zero, exact finite covariance summation.
    moments=e.haar_cost_moments()
    assert moments["E_B"]==moments["E_F"]==F(5,2) and moments["E_u"]==0
    assert moments["Var_u"]==moments["Var_B"]+moments["Var_F"]-2*moments["Cov_BF"]
    assert F(7,8)**500<F(3,4)**207
    for n in (1,2,5,12):
        g=e.expected_gamma_cost(n,F(1),F(1))
        assert g["expected_energy"]==25*n*(n+1)
        assert g["mean_B"][-1]==F(5,4)*n*(n+1)
        count("expected_gamma_moment_probes")
    examples["haar_moments"]={k:str(v) for k,v in moments.items()}
    return dict(counts=counts,entropy=records,examples=examples,seed=hex(0x45523133),
        scope="exact finite enclosures and checks; Tao published fine-scale mixing is an explicit theorem dependency, not a numerical result or proof of Collatz")

if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
