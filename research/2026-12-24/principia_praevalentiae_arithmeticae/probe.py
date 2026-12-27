"""Exact selected prime-port sieve and marked adversarial envelope witness."""
import gzip
import hashlib
import importlib.util
import json
import math
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
if hasattr(sys,"set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)  # exact locally generated rational witnesses
from observational_succ.duck_bbp import forcing,tail_interval
PARENT=Path(__file__).resolve().parent.parent/"principia_coercivitatis_selectivae"
spec=importlib.util.spec_from_file_location("cs",PARENT/"probe.py")
cs=importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)
b=16


def primes(n):
    a=bytearray(b"\1")*(n+1);a[:2]=b"\0\0"
    for p in range(2,math.isqrt(n)+1):
        if a[p]:
            a[p*p:n+1:p]=b"\0"*(((n-p*p)//p)+1)
    return [p for p in range(n+1) if a[p]]


def birth(p):
    assert p%4==1
    return ((p+7)//8,4) if p%8==1 else ((p+3)//8,-1)


def cut_schedule(B,k):
    m=b**k-1
    J=0; cuts=[]
    for j in range(2*B):
        def level(t):
            return m*F(b**max(j-t,0),b**max(t-j,0))*forcing(t+1)/15
        while level(J+1)>=1:
            J+=1
        assert level(J)>=1>level(J+1)
        if cuts:
            assert J-cuts[-1] in (0,1)
        if J>=1:
            assert forcing(J+1)/forcing(J+2)*b<b*b
        cuts.append(J)
    return cuts


def prime_band(B,k,cuts):
    m=b**k-1
    pp=[p for p in primes(25*B//4) if 6*B<p and p%4==1 and m%p]
    assert pp
    J0,J1=cuts[B],cuts[-1]
    # all effective odd pole denominators through J1+1 in actual source
    envelope=8*(J1+1)-3
    for p in pp:
        t,c=birth(p)
        assert t<=J0 and t<J0+1 and p*p>envelope and 3*p>envelope
        # Verify unique actual pole, including signed half coefficients.
        hits=[]
        for u in range(1,J1+2):
            for denominator,coeff in ((8*u-7,F(4)),(2*u-1,F(-1,2)),
                                        (8*u-3,F(-1)),(4*u-1,F(-1,2))):
                if denominator%p==0:
                    hits.append((u,denominator,coeff))
        assert hits==[(t,p,F(c))]
    return pp


def primary(x,p):
    v=p*x
    assert v.denominator%p
    return v.numerator*pow(v.denominator,-1,p)%p


def R(p,m,i,j):
    t,c=birth(p)
    assert i>=t and j>=i
    return m*c*(pow(b,j-t,p)-pow(b,i-t,p))%p


def lag_bank(B,pp):
    data=[]
    for h in range(1,B):
        aliases=[p for p in pp if pow(b,h,p)==1]
        product=math.prod(aliases)
        assert (b**h-1)%product==0
        assert product<=b**h-1
        data.append(aliases)
    return data


def block(i,B,q):
    # same partition as CS: [floor(wB/q),floor((w+1)B/q))
    return min(q-1,((i-B+1)*q-1)//B)


def cp_profile(S,B,j,m,pp,aliases,complements):
    K=len(S)
    if not K:
        return dict(K=0)
    q=math.isqrt(K-1)+1
    H=(B+q-1)//q
    groups=[[] for _ in range(q)]
    for i in S:
        groups[block(i,B,q)].append(i)
    assert all(not s or s[-1]-s[0]<H for s in groups)
    nP=len(pp); CP=[]; CC=[]
    direct_primary={D:0 for D in (1,2,4)}
    direct_complement={D:0 for D in (1,2,4)}
    laghist=Counter()
    base=sum(bool(s) for s in groups)
    alias_mean=F(base,K)
    for s in groups:
        if not s: continue
        hists=Counter(y-x for a,x in enumerate(s) for y in s[a+1:])
        laghist.update(hists)
        alias_mean+=sum(F(2*c*len(aliases[d-1]),K*len(s)*nP) for d,c in hists.items())
    for p in pp:
        cp=F(); cc=F()
        for w,s in enumerate(groups):
            if not s: continue
            rp=Counter(R(p,m,i,j) for i in s)
            cbin=Counter(complements[p][i] for i in s)
            cp+=F(sum(c*c for c in rp.values()),K*len(s))
            cc+=F(sum(c*c for c in cbin.values()),K*len(s))
            for D in direct_primary:
                direct_primary[D]+=sum(sorted(rp.values(),reverse=True)[:D])
                direct_complement[D]+=sum(sorted(cbin.values(),reverse=True)[:D])
        assert cc<=403*cp and cp<=403*cc
        CP.append(cp); CC.append(cc)
    actual=sum(CP)/nP
    assert actual==alias_mean
    maxalias=max((len(aliases[h-1]) for h in range(1,H)),default=0)
    finite_cap=min(F(1),F(q,K)+F(maxalias,nP))
    assert actual<=finite_cap
    primary_list={D:F(value,K*nP) for D,value in direct_primary.items()}
    complement_list={D:F(value,K*nP) for D,value in direct_complement.items()}
    for D,u in primary_list.items():
        assert u*u<=D*actual
        assert complement_list[D]**2<=D*sum(CC)/nP<=403*D*actual
    return dict(K=K,q=q,H=H,blocks=[len(s) for s in groups],C_p=CP,mean=actual,
                histogram_exact=alias_mean,finite_cap=finite_cap,
                complementary_C_p=CC,complementary_mean=sum(CC)/nP,
                primary_list=primary_list,complement_list=complement_list,
                lag_histogram=dict(laghist))


def native(B,k,archived=False):
    cuts=cut_schedule(B,k); pp=prime_band(B,k,cuts); aliases=lag_bank(B,pp)
    data=cs.native(B,k)
    if archived:
        prior=json.loads(gzip.decompress((PARENT/"receipt.json.gz").read_bytes()))
        old=next(d for d in prior["native"] if d["B"]==B and d["k"]==k and not d["hostile"])
        assert [(r["j"],r["J"],r["flags"]) for r in old["rows"]]==[(r["j"],r["J"],r["flags"]) for r in data["rows"]]
        assert [r["full_row_sha256"] for r in old["rows"]]==[hashlib.sha256(cs.encode(r).encode()).hexdigest() for r in data["rows"]]
    m=b**k-1; M=data["M"]; rho=F(1,M)
    ports=0; correction_ports=0; actual=[]
    for row in data["rows"]:
        j=row["j"]; J=row["J"]
        assert cuts[j]==J
        S=[i for i,flag in zip(range(B,j),row["flags"]) if flag!="0"]
        comp={p:{} for p in pp}; comp_records=[]
        # All possible contacts, plus a deterministic noncontact anchor per row.
        probe=sorted(set(S+([B] if j>B else [])))
        for i in probe:
            q=m*(b**j-b**i); raw=q*row["center"]; lo=q*row["lo"];hi=q*row["hi"]
            for p in pp:
                r=R(p,m,i,j)
                assert r==primary(raw,p); ports+=1
                complement=(raw-F(r,p))%1
                assert complement.denominator%p
                c=cs.floor(p*complement)
                c_l=cs.floor(p*((lo-F(r,p))%1))
                if i in S:
                    assert cs.contacts(lo,hi,rho)[1]
                    assert 0<=raw-lo<F(16,B)
                    T=cs.ceil(p*(rho+F(16,B)))+1
                    rem=(r+c)%p
                    assert T<=201 and min(rem,p-rem)<=T
                    T_l=cs.ceil(p*(rho+F(64,B*B)))+1
                    rem_l=(r+c_l)%p
                    assert min(rem_l,p-rem_l)<=T_l
                    comp[p][i]=c
                    correction_ports+=1
                    comp_records.append((i,p,r,c,c_l))
        result=cp_profile(S,B,j,m,pp,aliases,comp)
        # Raw rational source fields regenerated by CS; row upper center and
        # corrections included via hash of exact CS row, all contact labels retained.
        source_hash=hashlib.sha256(cs.encode(row).encode()).hexdigest()
        actual.append(dict(j=j,J=J,flags=row["flags"],source_row_sha256=source_hash,
                           records=comp_records,profile=result))
    return dict(B=B,k=k,primes=pp,births=[birth(p) for p in pp],cuts=cuts[B:],
                active_aliases=aliases,ports=ports,contact_ports=correction_ports,
                contacts=sum(data["plus"]),rows=actual)


def prime_shadow(B,k,H0,R0):
    cuts=cut_schedule(B,k)
    fresh=[p for p in primes(16*B) if p>8*B and p%4==1]
    pairs=[]
    centers=set()
    for a,p in enumerate(fresh):
        t,_=birth(p)
        for s in fresh[a+1:]:
            u,_=birth(s)
            if u-t>H0:
                break
            assert s-p<=8*H0+4
            pairs.append((p,s,t,u))
            centers.update([t,u])
    arrivals=[j for j in range(B,2*B) if any(abs(cuts[j]-t)<=R0 for t in centers)]
    assert len(arrivals)<=3*(2*R0+1)*2*len(pairs)
    # finite explicit wheel control for fixed differences; all counted primes
    # exceed these trial primes. This is not the asymptotic Selberg estimate.
    wheel=[3,5,7,11,13,17,19,23,29,31]
    assert all(all(p%z and s%z for z in wheel) for p,s,_,_ in pairs)
    return dict(B=B,k=k,H0=H0,R0=R0,fresh=fresh,pairs=pairs,arrivals=arrivals)


def hostile_envelope(B,k):
    cuts=cut_schedule(B,k); pp=prime_band(B,k,cuts); J0=cuts[B]
    qps=[p for p in primes(8*J0-3) if p not in pp and p>2 and
         ((p%4==1 and p<=8*J0-3) or (p%4==3 and p<=4*J0-1))]
    Q=math.prod(qps)
    env=1
    for u in range(1,J0+1):
        env=math.lcm(env,8*u-7,2*u-1,8*u-3,4*u-1)
    assert env%Q==0 and math.gcd(Q,2*math.prod(pp))==1
    m=b**k-1
    # independently certified deep common source interval.
    # Precision must track the actual envelope denominator, not a fixed
    # number of lookahead digits: holdout B=768 exposed that distinction.
    fine_depth=max(2*B+k+24,(Q.bit_length()+3)//4+4)
    A0,A1=tail_interval(0,fine_depth)
    assert A1-A0<F(1,Q)
    s=F(cs.floor(-((A0+A1)/2)*Q),Q)
    assert max(abs(A0+s),abs(A1+s))<F(2,Q)
    M=cs.power_floor(B)[1]; rho=F(1,M)
    # proves ALL pairs of this finite shell are certain contacts,
    # using uniform CS-2 and the certified literal analytic shift.
    assert F(2*m*b**(2*B),Q)+F(64,B*B)<rho
    # Make raw anchors and prove exact matching at sampled rows.
    selected=set([B,B+1,B+B//2,2*B-1])
    Jset={cuts[j] for j in selected}
    U=F(); marks={}
    for J in range(1,max(Jset)+1):
        U=b*U+forcing(J)
        if J in Jset:
            delta=forcing(J+1)/F(15*b**J)
            V=U+forcing(J+1)/15
            marks[J]=(V/b**J,delta,V)
    witness=[]; checks=0
    for j in sorted(selected):
        J=cuts[j];center,delta,V=marks[J]
        for i in sorted({B,max(B,j-1),max(B,(B+j)//2)}):
            if i>=j:continue
            q=m*(b**j-b**i);x=q*center;y=x+q*s
            assert cs.gi.crt(x)[:2]==cs.gi.crt(y)[:2]
            for p in pp:
                assert primary(x,p)==primary(y,p)==R(p,m,i,j);checks+=1
            c1,c2=cs.correction(J)
            lo=q*(center-delta*min(F(1),c1)+s)
            hi=q*(center-delta*max(F(),c1-c2)+s)
            assert cs.contacts(lo,hi,rho)==(1,1)
            witness.append(dict(i=i,j=j,J=J,raw=x,mutated=y,orig_crt=cs.gi.crt(x),
                                wrong_crt=cs.gi.crt(y),raw_primary=[primary(x,p) for p in pp],
                                interval=[lo,hi]))
    return dict(B=B,k=k,primes=pp,J0=J0,Q=Q,Q_primes=qps,envelope_sha256=hashlib.sha256(str(env).encode()).hexdigest(),
                seed=s,source=[A0,A1],fine_depth=fine_depth,uniform_upper=F(2*m*b**(2*B),Q)+F(64,B*B),
                radius=rho,certain_pairs=B*(B-1)//2,primary_checks=checks,anchors=witness)


def control_profiles(B=128,k=1):
    cuts=cut_schedule(B,k);pp=prime_band(B,k,cuts);aliases=lag_bank(B,pp)
    j=2*B-1; m=b**k-1
    # A synthetic fully anticoupled complement on all predecessors,
    # allowed only as a list/entropy calibration, not a source.
    S=list(range(B,j))
    comp={p:{i:(-R(p,m,i,j))%p for i in S} for p in pp}
    nearlock=cp_profile(S,B,j,m,pp,aliases,comp)
    # Calibrate exact lag equality and nonvacuous primary list bound.
    assert nearlock["mean"]<1
    assert nearlock["primary_list"][1]<1
    # A deliberate alias mutation (claim all p alias at lag one) fails
    # the exact divisibility receipt since p>6B>b-1.
    assert aliases[0]==[] and (b-1)%math.prod(pp)!=0
    return dict(B=B,profile=nearlock,mutated_alias_refused=True)


def run():
    return dict(scope="exact finite native prime-port witnesses and varying rational wrong-seed control",
                native=[native(128,1,True),native(256,2,True)],
                shadows=[prime_shadow(128,1,1,2),prime_shadow(256,2,2,4),prime_shadow(4096,1,2,16)],
                hostile=hostile_envelope(512,1),
                control=control_profiles())


def encode(obj):
    return json.dumps(obj,default=str,sort_keys=True,separators=(",",":"))


if __name__=="__main__":
    print(encode(run()))
