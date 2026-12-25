"""Native RC exact certificates. No complex floating evaluation, no guessed digits.
Log/compensation intervals are rigorous rational enclosures; shell probes are finite.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod, factorial, comb, isqrt
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import json, gzip, hashlib

ROOT = Path(__file__).resolve().parent
spec = spec_from_file_location("rc_cc", ROOT.parent/"principia_continuationis_causalis/probe.py")
CC = module_from_spec(spec)
spec.loader.exec_module(CC)
B, LANES, C = 16, CC.LANES, F(15,64)
MODULI = (3,5,7,9,11,17,25,49,121,257,65537)
PRIME_POWERS = ((3,1),(5,1),(7,1),(11,1),(17,1),(3,2),(5,2),(7,2),(11,2))
SCALE = 2**48


def lane_difference(J,r,l,c):
    return F(c*8**r*factorial(r),prod(8*J+l+8*h for h in range(r+1)))


@lru_cache(None)
def diff(J,r):
    return sum((lane_difference(J,r,l,c) for l,c in LANES),F(0))


def gate(J,M):
    return sum(c for l,c in LANES if (8*J+l)%M==0)


def lane_sites(M):
    if M <= 1 or M%2==0: raise ValueError("odd nontrivial primary modulus required")
    return tuple((-pow(8,-1,M)*l%M,c) for l,c in LANES)


def gate_hist(M):
    out=[0]*M
    for r,c in lane_sites(M):out[r]+=c
    return out


def reduced_pp(v,p,e):
    """Exact Q[X]/Phi_(p^e); Phi=sum_{i=0}^{p-1} X^(i*p^(e-1))."""
    M=p**e
    if len(v)!=M:raise ValueError("wrong period")
    d=M//p; phi=M-d; out=list(v)
    for j in range(M-1,phi-1,-1):
        a=out[j]
        for i in range(p):out[j-phi+i*d]-=a
    assert not any(out[phi:])
    return tuple(out[:phi])


def phase_hist_gate(M,a,d=0):
    out=[0]*M
    for r,c in lane_sites(M):out[(a*(r+d))%M]+=c
    return out


def direct_diagonal_hist(M,a,d):
    out=[0]*M
    for u in range(M):out[a*u%M]+=gate(u-d,M)
    return out


def pure_character_hist(M,a,s,d):
    out=[0]*M
    for u in range(M):out[(a*u+s*(u-d))%M]+=1
    return out


def inverse_gate_hist(p,e,hist):
    """Exact unnormalized inverse DFT. Orthogonality in the group ring.
    hist[a]=sum_r gate(r) X^(a*r); sum_a hist[a] X^(-a*u)
    reduces in the primitive cyclotomic quotient to M times the gate.
    (For composite M the unreduced off-zero histogram need not be uniform.)
    """
    M=p**e;out=[]
    for u in range(M):
        v=[0]*M
        for a,h in enumerate(hist):
            for exponent,c in enumerate(h):
                if c:v[(exponent-a*u)%M]+=c
        reduced=reduced_pp(v,p,e)
        assert not any(reduced[1:])
        out.append(F(reduced[0],M))
    return out


def shift_hist(v,s):
    return [v[(i-s)%len(v)] for i in range(len(v))]


def spectrum_receipt():
    cases=[]; n=0; inverse=0; matched=0
    for p,e in PRIME_POWERS:
        M=p**e
        hist=[phase_hist_gate(M,a) for a in range(M)]
        rows=[]
        for a,h in enumerate(hist):
            reduced=reduced_pp(h,p,e)
            assert bool(any(reduced))==(a!=0)
            # Separate direct chronological diagonal enumeration. Every d sampled.
            for d in range(M):
                direct=direct_diagonal_hist(M,a,d)
                assert direct==shift_hist(h,a*d)
                n+=1
            # Ideal lag-dependent Fourier mode: the delta at n=a is not an assumed DC.
            for d in (0,1,M-1):
                assert reduced_pp(pure_character_hist(M,a,-a,d),p,e)==reduced_pp([M if i==a*d%M else 0 for i in range(M)],p,e)
                assert not any(reduced_pp(pure_character_hist(M,a,(-a+1)%M,d),p,e))
                matched+=2
            rows.append({"a":a,"residue_factor_group_ring":h,"cyclotomic_reduction":list(reduced),
                         "satellite_class_mod_M":a if a else None})
        recovered=inverse_gate_hist(p,e,hist)
        assert recovered==gate_hist(M)
        inverse+=M
        cases.append({"prime":p,"exponent":e,"M":M,"lane_sites":lane_sites(M),
                      "gate":gate_hist(M),"recovered":list(map(str,recovered)),"rows":rows})
    return {"cases":cases,"diagonal_hist_checks":n,"inverse_coordinates":inverse,"pure_character_checks":matched}


def interval(lo,hi):
    assert lo<=hi
    return (F(lo),F(hi))


def add(x,y):return x[0]+y[0],x[1]+y[1]
def scale(x,a):return (x[0]*a,x[1]*a) if a>=0 else (x[1]*a,x[0]*a)
def mul(x,y):
    v=[a*b for a,b in product(x,y)]
    return min(v),max(v)
def overlap(x,y):return max(x[0],y[0])<=min(x[1],y[1])
def round_interval(x):
    return F((x[0]*SCALE).__floor__(),SCALE),F((x[1]*SCALE).__ceil__(),SCALE)
def power(x,q):
    assert x[0]>=0 and q>=0
    return x[0]**q,x[1]**q
def mark(x):return list(map(str,x))


@lru_cache(None)
def log_unit(x,terms=17):
    """For 1<=x<=2, exact atanh-series + positive geometric remainder."""
    assert 1<=x<=2
    t=(x-1)/(x+1)
    s=2*sum((t**(2*h+1)/(2*h+1) for h in range(terms)),F(0))
    rem=2*t**(2*terms+1)/((2*terms+1)*(1-t*t))
    return s,s+rem


@lru_cache(None)
def log_int(n):
    assert n>=1
    p=n.bit_length()-1
    return round_interval(add(scale(log_unit(F(2)),p),log_unit(F(n,2**p))))


def factor(n):
    assert n>=1
    out={};p=2
    while p*p<=n:
        if n%p==0:
            a=0
            while n%p==0:n//=p;a+=1
            out[p]=a
        p=3 if p==2 else p+2
    if n>1:out[n]=1
    return out


def log_carry(J,P=None):
    """Complete literal log carry and exact prime factor witness, no float."""
    factors=[]; votes={}
    for l,c in LANES:
        n=8*J+l
        ff=factor(n)
        assert prod(p**a for p,a in ff.items())==n
        factors.append({"l":l,"c":c,"n":n,"factorization":ff})
        for p,a in ff.items():
            for e in range(1,a+1):
                votes[p,e]=votes.get((p,e),0)+c
    full=odd=dyadic=small=large=large_power=(F(0),F(0))
    for (p,a),c in votes.items():
        t=scale(log_int(p),c)
        full=add(full,t)
        if p==2:dyadic=add(dyadic,t)
        else:
            odd=add(odd,t)
            if P is not None:
                if p**a<=P:small=add(small,t)
                elif a==1:large=add(large,t)
                else:large_power=add(large_power,t)
    # Independent endpoint logs and exact rational product reconstruction.
    direct=(F(0),F(0));ratio=F(1);rebuild=F(1)
    for l,c in LANES:
        n=8*J+l
        direct=add(direct,scale(log_int(n),c));ratio*=F(n)**c
    for (p,a),c in votes.items():rebuild*=F(p)**c
    assert ratio==rebuild
    assert overlap(full,direct) and overlap(dyadic,scale(log_int(2),-5))
    assert overlap(odd,add(full,scale(log_int(2),5)))
    if P is not None:assert overlap(odd,add(add(small,large),large_power))
    return {"factors":factors,"votes":[[p,a,c] for (p,a),c in sorted(votes.items())],
            "ratio":str(ratio),"full":full,"odd":odd,"dyadic":dyadic,
            "small":small,"large_prime":large,"large_power":large_power}


def response_interval(k,j,J,r,N=7,lane=None):
    """Exact finite geometric tail, with magnitude monotonic in source cut."""
    s=(B**k-1)*F(B)**(j-J)
    if lane is None:
        f=lambda h:diff(J+h,r)
    else:
        l,c=lane
        f=lambda h:lane_difference(J+h,r,l,c)
    a=s*sum((f(h)/B**(h+1) for h in range(N)),F(0))
    tail=s*f(N)/((B-1)*B**N)
    return interval(min(a,a+tail),max(a,a+tail))


def cutoff_run(k,X,N):
    J=CC.cut_at(k,X)
    m=B**k-1
    for j in range(X,X+N):
        while m*F(B)**(j-J-1)*CC.g(J+1)>=B-1:J+=1
        assert m*F(B)**(j-J)*CC.g(J)>=B-1
        yield j,J


def shell(k,X):
    P=max(2,X//8); rows=[]; previous_d=None; blocks=0
    bins={q:{name:(F(0),F(0)) for name in ("weight","odd","full","dyadic","small","large_prime","large_power")} for q in (0,1,2)}
    gs={M:0 for M in MODULI};gmax={M:0 for M in MODULI};gmin=gmax.copy()
    weighted={M:{q:(F(0),F(0)) for q in (1,2)} for M in MODULI}
    block_partial={M:0 for M in MODULI}
    variation_control=0
    for j,J in cutoff_run(k,X,X):
        d=j-J
        if d!=previous_d:
            assert previous_d is None or d==previous_d+1
            previous_d=d;blocks+=1;block_partial={M:0 for M in MODULI}
        eps=response_interval(k,j,J,1)
        weight={q:round_interval(power(eps,q)) for q in (0,1,2)}
        weights={q:power(eps,q) for q in (1,2)}
        assert eps[0]>0
        carry=log_carry(J,P)
        for q in bins:
            bins[q]["weight"]=add(bins[q]["weight"],weight[q])
            for name in bins[q]:
                if name!="weight":bins[q][name]=add(bins[q][name],round_interval(mul(weight[q],carry[name])))
        gates={}
        for M in MODULI:
            a=gate(J,M);gates[M]=a
            gs[M]+=a;gmax[M]=max(gmax[M],gs[M]);gmin[M]=min(gmin[M],gs[M])
            block_partial[M]+=a
            assert abs(block_partial[M])<=8
            for q in (1,2):weighted[M][q]=add(weighted[M][q],round_interval(scale(weights[q],a)))
        # Deliberately phase-aligned synthetic control (not authentic harmonic).
        variation_control+=abs(gates[7])
        rows.append({"j":j,"J":J,"d":d,"epsilon":mark(eps),"lane_factorization":carry["factors"],
                     "primary_votes":carry["votes"],"log_ratio":carry["ratio"],"gates":gates})
    assert all(gmax[M]-gmin[M]<=8*blocks for M in MODULI)
    for q,b in bins.items():
        assert overlap(b["odd"],add(add(b["small"],b["large_prime"]),b["large_power"]))
        assert overlap(b["odd"],add(b["full"],scale(mul(b["weight"],log_int(2)),5)))
    return {"k":k,"X":X,"P":P,"blocks":blocks,"rows":rows,"gate_totals":gs,
            "gate_partial_range":{M:gmax[M]-gmin[M] for M in MODULI},
            "weighted_gate_totals":{M:{q:mark(x) for q,x in z.items()} for M,z in weighted.items()},
            "phase_aligned_control_abs_gate_7":variation_control,
            "log_weighted_shell_enclosures":{q:{name:mark(x) for name,x in b.items()} for q,b in bins.items()}}


def primary_coords(x,possible_primes):
    x=F(x);D=x.denominator;remaining=D;out=[]
    for p in possible_primes:
        P=1
        while remaining%p==0:remaining//=p;P*=p
        if P>1:
            beta=x.numerator*pow(D//P,-1,P)%P
            out.append((p,P,beta))
    assert remaining==1
    assert sum((F(beta,P) for p,P,beta in out),F(0))%1==x%1
    return out


def contact_weight(p,t):
    """Integer-exponent transport at fixed odd prime, symbolic rational mark."""
    l=p*t%8
    lane=dict(LANES)
    if l not in lane:return F(0)
    sp=1 if p%8 in (1,7) else -1
    return F(lane[l]*sp**t,t)*F(2)**((l-t)//2)


def rotating_charge(p,J):
    """p^2>8J+6 is needed for reduction to valuation-one marks, not for Q itself."""
    assert p>5 and len(factor(p))==1 and factor(p).get(p)==1
    contacts=[];q=F(0)
    for t in range(1,(8*J+6)//p+1):
        l=p*t%8
        if l not in dict(LANES):continue
        i=(p*t-l)//8
        if not 0<=i<=J:continue
        w=contact_weight(p,t);mult=F(15,16) if i<J else F(1)
        q+=mult*w
        contacts.append({"t":t,"l":l,"i":i,"weight":str(w),"endpoint_multiplier":str(mult)})
    if contacts:assert q*(1 if p%4==1 else -1)>0
    return q,contacts


def mod_rat(x,p):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,p)%p


def primary_transport_receipt():
    # Recover same normalized residue by direct literal prefix mod p *without*
    # computing high clock huge raw rationals; small actual raw state checked independently.
    cases=[]; endpoint=0;nonzero=0; absent=0;aliases=0;zero_mod=0
    primes=(17,19,29,31,41,43,53,59,61,67,71,73,97,101,103,127,257,509)
    families={}
    for p in (17,29,19,31):
        v=[contact_weight(p,t) for t in range(1,9)]
        families[p%8]=list(map(str,v))
    assert families[1]==families[5] and families[3]==families[7]
    assert families[1]!=families[3]
    for p in primes:
        sp=1 if p%8 in (1,7) else -1
        assert pow(2,(p-1)//2,p)==sp%p
        for t in range(1,33):
            assert contact_weight(p,t+8)==contact_weight(p,t)*F(t,16*(t+8))
        # Each actual lane birth, immediate predecessor and successor, plus a final cut.
        Js={0,max(0,(p*p-7)//8)}
        for t in range(1,13):
            l=p*t%8
            if l not in dict(LANES):continue
            i=(p*t-l)//8
            Js.update((max(0,i-1),i,i+1))
        for J in sorted(Js):
            if 8*J+6>=p*p:continue
            q,contacts=rotating_charge(p,J)
            # Independent direct enumeration of all i,l contacts with integer modular radix.
            hits=[];value=0
            for i in range(J+1):
                for l,c in LANES:
                    n=8*i+l
                    if n%p:continue
                    t=n//p
                    assert t%p
                    v=c*pow(t,-1,p)*pow(B,-i,p)
                    a=15*pow(16,-1,p) if i<J else 1
                    value=(value+a*v)%p
                    hits.append((i,l,t))
            assert hits==[(v["i"],v["l"],v["t"]) for v in contacts]
            assert mod_rat(q,p)==value
            if any(v["i"]==J for v in contacts):endpoint+=1
            if contacts:
                nonzero+=1
                if not value:zero_mod+=1 # finite p below the theoretical height threshold is not excluded
                a=q.numerator
                assert (a>0)==(p%4==1)
            else:
                absent+=1;assert value==0
            cases.append({"p":p,"J":J,"charge":str(q),"normalized_residue":value,"contacts":contacts})
    # On actual native chronology test all eligible valuation-one denominators against raw-state p coordinate.
    actual=[]
    for k,j,t in ((1,63,8),(2,129,9),(4,211,8)):
        n=CC.AP.Native(k,j+t)
        for i in range(j,j+t+1):
            J=n.cut[i];x=n.om[i];m=n.m
            for p in {p for z in range(J+1) for l,c in LANES for p in factor(8*z+l) if p>5 and p*p>8*J+6 and m%p}:
                q,cnt=rotating_charge(p,J)
                predicted=(m*pow(B,i,p)*mod_rat(q,p))%p
                assert mod_rat(p*x,p)==predicted
                assert bool(x.denominator%p==0)==bool(predicted)
                actual.append({"k":k,"j":i,"J":J,"p":p,"charge":str(q),"beta":predicted,"contacts":cnt})
    return {"family_table":families,"cut_cases":cases,"endpoint_cases":endpoint,"nonempty_rational_charges":nonzero,
            "empty_charges":absent,"finite_mod_p_zeros":zero_mod,"actual_raw_coordinate_checks":actual}


def native_history(k,j,t):
    n=CC.AP.Native(k,j+t)
    primes=sorted({2}|{p for J in range(n.cut[-1]+2) for l,c in LANES for p in factor(8*J+l)})
    rows=[]
    for i in range(j,j+t+1):
        J=n.cut[i]; x=n.om[i];coords=primary_coords(x,primes)
        assert n.gam[i]==x%1 and n.W[i]==x.__floor__()
        # Directly verify the denominator-valuation derived CRT coordinates.
        D=x.denominator
        assert all((x.numerator-beta*(D//P))%P==0 for p,P,beta in coords)
        r={"j":i,"J":J,"raw":str(x),"Gamma":str(n.gam[i]),"W":str(n.W[i]),"primary_coordinates":coords,
           "lane_factors":log_carry(J)["factors"]}
        if i<j+t:
            r.update({"kick":str(n.kicks[i]),"winding":n.w[i],"advance":n.edges[i],
                      "force_primary_coordinates":primary_coords(n.kicks[i],primes)})
            assert n.om[i+1]==B*x-n.kicks[i]
        rows.append(r)
    return {"k":k,"j":j,"t":t,"rows":rows}


def high_samples():
    out=[]
    for k in (1,2,4):
        for j in (37,191,1009,16387,1048583,12582917,1518488664):
            J=CC.cut_at(k,j)
            v=[]
            for r in range(1,5):
                lanes=[response_interval(k,j,J,r,lane=a) for a in LANES]
                total=response_interval(k,j,J,r)
                s=tuple(sum((x[i] for x in lanes),F(0)) for i in (0,1))
                assert overlap(s,total) and total[0]>0
                v.append({"r":r,"lanes":list(map(mark,lanes)),"total":mark(total),
                          "normalized_sum":mark(scale(total,j**r)),
                          "normalized_lanes":list(map(mark,[scale(x,j**(r-1)) for x in lanes]))})
            vv=log_carry(J)
            out.append({"k":k,"j":j,"J":J,"d":j-J,"responses":v,"primary_factors":vv["factors"],
                        "primary_votes":vv["votes"],"log_ratio":vv["ratio"]})
    return out


def main():
    spec=spectrum_receipt()
    transport=primary_transport_receipt()
    samples=high_samples()
    shells=[shell(k,X) for k,X in ((1,128),(2,257),(3,1024),(4,513))]
    histories=[native_history(k,j,t) for k,j,t in ((1,63,13),(2,117,17),(4,181,19))]
    receipt={"source_lanes":LANES,"spectrum":spec,"shells":shells,"high_local_samples":samples,
             "native_raw_histories":histories,"large_primary_transport":transport,
             "pole_types":{"signed_lane_line":"2-r","signed_sum_line":"1-r",
                           "mixed_satellites":"sigma=1-t+4*pi*i*n/(M*log(16))",
                           "all_prime_log_line":"-q","odd_prime_log_line":"1-q",
                           "dyadic_log_coefficient":"-5*log(2)"},
             "controls":{"counterfeit_weights":[3,-1,-1,-1],"phase_aligned_gate":"sign(A_7)",
                         "collision_moduli":[3,5],"log_aperture_note":"finite shells not asymptotic proof"}}
    data=json.dumps(receipt,sort_keys=True,separators=(",",":")).encode()
    blob=gzip.compress(data,mtime=0);(ROOT/"receipt.json.gz").write_bytes(blob)
    result={"receipt_sha256":hashlib.sha256(blob).hexdigest(),"diagonal_hist_checks":spec["diagonal_hist_checks"],
            "pure_character_checks":spec["pure_character_checks"],"inverse_coordinates":spec["inverse_coordinates"],
            "moduli":[p**e for p,e in PRIME_POWERS],
            "rotating_charge_cut_cases":len(transport["cut_cases"]), "rotating_charge_endpoint_cases":transport["endpoint_cases"],
            "rotating_charge_finite_mod_p_zeros":transport["finite_mod_p_zeros"],
            "rotating_charge_actual_raw_checks":len(transport["actual_raw_coordinate_checks"]),
            "shell_rows":sum(len(s["rows"]) for s in shells),"native_raw_rows":sum(len(h["rows"]) for h in histories),
            "high_local_samples":len(samples),"high_local_max_j":max(v["j"] for v in samples),
            "shells":[{key:s[key] for key in ("k","X","P","blocks","gate_partial_range","gate_totals","phase_aligned_control_abs_gate_7","log_weighted_shell_enclosures")} for s in shells],
            "note":"Exact finite checks; asymptotic claims follow from proofs, not from these samples. Native selected harmonics remain open."}
    (ROOT/"RESULTS.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="shells"},indent=2,sort_keys=True))

if __name__=="__main__":main()
