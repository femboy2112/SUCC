"""Reproducible arithmetic receipts; floating Mellin checks separate."""
from fractions import Fraction as Q
from pathlib import Path
import copy
import json
import sys
import importlib.util
import sympy as S
import mpmath as mp
from agreement import *
from tomography import *

def parent_rg():
    p=Path(__file__).resolve().parents[2]/"2026-12-23"/"principia_reciprocitatis_geometricae"/"probe.py"
    s=importlib.util.spec_from_file_location("parent_rg",p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m

def parent_source():
    p=Path(__file__).resolve().parents[3]/"observational_succ"/"duck_bbp.py"
    s=importlib.util.spec_from_file_location("parent_source",p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m

def run():
    R=parent_rg();D=parent_source()
    # Native exact source A: positive split vs literal pole vs existing closed form.
    for j in range(1,151):
        assert pole(j)==positive_pole(j)==D.forcing(j)
    rows=[record(n,4,8) for n in range(0,32)]
    held=[record(n,7,12) for n in (71,97,131)]
    for r in rows+held:
        assert verify_record(r)
        assert D.lifted_orbit(r["n"])==unpack_q(r["U"])
        lo,hi=D.tail_interval(r["n"],r["J"]-r["n"])
        assert lo==unpack_q(r["tail"]) and hi-lo==unpack_q(r["omitted_upper"])
    b0=make_block(rows[:11])
    b1=make_block(rows[11:22],bytes.fromhex(b0["hash"]),1)
    b2=make_block(rows[22:],bytes.fromhex(b1["hash"]),2)
    chain=[b0,b1,b2]
    assert verify_chain(chain,0,4)
    openings=0
    for block in chain:
        data=[block["meta"],*block["rows"]]
        for i in range(len(data)):
            sib=opening(data,i)
            assert verify_opening(data[i],i,len(data),sib,root(data))
            assert not verify_opening(data[i],(i+1)%len(data),len(data),sib,root(data))
            openings+=1
    # Re-mined false output and skipped chronology: envelope passes, semantics do not.
    wrong=copy.deepcopy(rows[:11]);wrong[1]["word"]^=1
    forged=make_block(wrong)
    assert verify_chain([forged],0,4,semantic=False) and not verify_chain([forged],0,4)
    gap=make_block([rows[0],*rows[2:11]])
    assert verify_chain([gap],0,4,semantic=False) and not verify_chain([gap],0,4)
    wrong_deck=copy.deepcopy(rows[:11]);wrong_deck[2]["deck"]=str(int(wrong_deck[2]["deck"])+1)
    forged_deck=make_block(wrong_deck)
    assert verify_chain([forged_deck],0,4,semantic=False) and not verify_chain([forged_deck],0,4)
    # Same semantic payload, distinct valid witness horizons.
    alternate=record(5,4,13)
    assert alternate["word"]==rows[5]["word"] and alternate["J"]!=rows[5]["J"]
    assert root([alternate])!=root([rows[5]]) and verify_record(alternate)
    # A finite report collision: additional lawful observation splits the fiber.
    target=[r["word"] for r in rows];reports=[r["n"]%4 for r in rows]
    candidates=[(i,j) for i in range(len(rows)) for j in range(i+1,len(rows))
                if reports[i]==reports[j] and target[i]!=target[j]]
    i,j=candidates[0]
    guess,ceiling,K=budget(target,reports);assert guess<=ceiling
    for w in (1,2,3):
        B=16**w
        g,c,k=budget(list(range(B)),[i%4 for i in range(B)])
        assert g==c==Q(4,B)
    locked=[0]*32
    assert exact_digit_pair_energy(locked,16**4)==1-Q(1,16**4)
    assert exact_digit_pair_energy(list(range(16)),16)==0
    e=exact_digit_pair_energy(target,16**4)
    ds=debt(target,reports,16**4)
    uniform_independent=debt(list(range(16))*2,[0]*16+[1]*16,16)
    uniform_resolved=debt(list(range(16)),list(range(16)),16)
    locked_independent=debt([7]*16,[i%4 for i in range(16)],16)
    mixed=debt([0,0,0,1],[0,0,1,1],2)
    assert uniform_independent==(0,0,0)
    assert uniform_resolved==(0,Q(15,16),Q(15,16))
    assert locked_independent==(Q(15,16),0,Q(15,16))
    assert mixed==(Q(1,8),Q(1,8),Q(1,4))
    # Small actual source lag chart, not the gigantic VC-02 coverage schedule.
    lags=[(record(n,2,10),record(n+5,2,10)) for n in (18,23,41,52)]
    tight=[(record(n,2,14),record(n+5,2,14)) for n in (18,23,41,52)]
    boxes=[]
    for m in (3,5,15):
        lo,hi=chart_interval(lags,m);l2,h2=chart_interval(tight,m)
        assert 0<=lo<=hi and 0<=l2<=h2 and max(lo,l2)<=min(hi,h2)
        assert h2-l2<hi-lo
        boxes.append({"m":m,"lo":str(lo),"hi":str(hi),"holdout_lo":str(l2),"holdout_hi":str(h2)})
    # Source moments independent parent check.
    checks=0
    for k,g in ((1,1),(3,2),(16,3),(48,7),(7,6)):
        for order in range(15):
            v=rate_moment(k,g,order)
            assert v==R.moments(k,g,order) and v>0
            checks+=1
    assert rate_moment(1,1,1)==Q(179,30)
    prony_checks=[]
    for k,g,nodes,weights in [(1,1,[-2*S.I,S.I],[S.Rational(2,3)+S.I/9,S.Rational(1,3)-S.I/7]),
                              (16,3,[-3*S.I,0,2*S.I],[1-S.I/2,S.Rational(1,9),2+S.I/3]),
                              (7,6,[-4*S.I,-S.I,S.I,3*S.I],[S.I/5,1+S.I/3,2-S.I/7,3])]:
        coeff=jet_coeffs(k,g,nodes,weights,2*len(nodes)+1)
        m=weighted_moments(k,g,coeff)
        assert m==[S.cancel(sum(w*x**j for x,w in zip(nodes,weights))) for j in range(len(m))]
        assert prony(m,len(nodes))==dict(zip(nodes,weights))
        prony_checks.append({"k":k,"g":g,"nodes":[str(v) for v in nodes],"weights":[str(v) for v in weights],
                             "jets":[str(v) for v in coeff],"moments":[str(v) for v in m]})
    # High precision, not interval proof.
    mp.mp.dps=75
    diag=[]
    for k,g in ((1,1),(16,3),(7,6)):
        for n in (11,173,3071):
            for w in (mp.mpf("-2.75"),mp.mpf("0"),mp.pi/mp.log(16)):
                x=response(n,k,g,w,mp);y=R.mellin_diagnostic(n,k,g,w,mp)
                assert abs(x-y)<mp.mpf("1e-60")
                diag.append({"k":k,"g":g,"n":n,"omega":mp.nstr(w,25),"error":mp.nstr(abs(x-y),8)})
    fs,ps,ns,errs=numeric_finite_alias(16,3,(17,103),mp)
    aliases={"indices":[17,103],"frequencies":[mp.nstr(x,60) for x in fs],"positive":[mp.nstr(x,60) for x in ps],
             "negative":[mp.nstr(x,60) for x in ns],"errors":[mp.nstr(x,8) for x in errs],
             "third_probe_gap":mp.nstr(abs(sum((p-q)*response(503,16,3,w,mp) for p,q,w in zip(ps,ns,fs))),20)}
    return {"scope":"exact rational and algebraic controls; explicitly finite, numerical diagnostics not interval certificates",
            "bitcoin_genesis_header":bitcoin_genesis(),"bitcoin_genesis_chainwork":str(chainwork(0x1d00ffff)),
            "source_exact_poles":150,"source_rows":rows,"fresh_holdout":held,
            "chain":chain,"merkle_openings":openings,"false_work_controls":{"wrong_word":forged,"missing_tick":gap,"integer_deck":forged_deck},
            "same_word_different_witness":alternate,"fiber_split":[rows[i]["n"],rows[j]["n"]],
            "report_guess":str(guess),"report_ceiling":str(ceiling),"report_cells":K,
            "finite_indicator_energy":str(e),"square_debt":list(map(str,ds)),
            "debt_controls":{k:list(map(str,v)) for k,v in (("uniform_independent",uniform_independent),("uniform_resolved",uniform_resolved),("locked_independent",locked_independent),("mixed",mixed))},"pair_chart":lags,"pair_chart_refined":tight,"pair_boxes":boxes,
            "rate_moment_checks":checks,"exact_prony":prony_checks,"numerical_response_checks":diag,"finite_alias_diagnostic":aliases}

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,separators=(",",":")))
