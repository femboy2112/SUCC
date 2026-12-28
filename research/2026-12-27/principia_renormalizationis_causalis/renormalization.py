"""Fixed-source vertex renormalization. All finite certificates exact."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import sys

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("renorm_diagrams",HERE.parent/"principia_diagrammatum_causalium/diagrams.py")
DG=module_from_spec(spec);sys.modules[spec.name]=DG;spec.loader.exec_module(DG)
OS,DC,R,N,GC=DG.OS,DG.DC,DG.R,DG.N,DG.GC


def history(x,n,verify=False):
    """Same actual source, not an arbitrary symbolic infinite tape."""
    return DG.history(x,DG.actual_ranks(x,n),verify)


def critical(s):
    """Exact critical time, causal birth product, relative vertices and TV.
    Observer window j=0,...,J-1; terminal state j=J is NOT sampled.
    """
    J=len(s["word"])
    if not J:raise ValueError("nonempty actual window")
    w=s["W"][:-1]; M=w[-1]; Z=sum(w)
    births=[F(s["x"]+1),*s["d"][:-1]]
    assert sum(births)==M
    assert list(GC.apply(1,F(1),births))==w
    assert list(GC.apply(-1,F(1),w))==births
    T=sum(i*a for i,a in enumerate(births))
    assert T==J*M-Z
    eps=T/(J*M)
    TV=sum(abs(v/Z-F(1,J)) for v in w)/2
    prefix=F(0);max_prefix=F(0)
    for i,v in enumerate(w,1):
        prefix+=v
        max_prefix=max(max_prefix,F(i,J)-prefix/Z)
    assert TV==max_prefix<=eps<1
    local=[];surv=F(1)
    for e,z,nextw in zip(s["edges"],s["W"],s["W"][1:]):
        p=1-F(2,2**e["k"])
        eta=p/(e["y"]+1)
        assert eta==e["d"]/nextw and 1-eta==z/nextw
        assert 0<=eta<F(1,2)
        surv*=1-eta
        if e["d"]:
            assert e["d"]*(e["y"]+1)/p==nextw
        local.append(dict(j=e["j"],p=p,eta=eta,
                          survival=surv,receiver=e["y"],rank=e["k"]))
    assert surv==s["W"][0]/s["W"][-1]
    # Actual rank-impulse, renormalized on RECEIVING time, divided by W time total.
    terminal=s["W"][-1];a=Z/(J*terminal)
    rr=[k-1 for k in s["word"]];Rsum=sum(rr)
    loss=sum(r*(1-v/terminal) for r,v in zip(rr,s["W"][1:]))/J
    impulse_error=((1-a)*F(Rsum,J)+loss)/a
    return dict(J=J,births=births,W=w,Z=Z,terminal=terminal,last=M,
                birth_lag=T,product_tv=eps,time_tv=TV,local=local,
                survival=surv,raw_R=Rsum,impulse_bound=impulse_error,
                a=a,rank_loss=loss)


def critical_cells(s,b,c):
    """All observer queries use the performed chronology, arbitrary depth."""
    if type(b) is not int or b<1 or type(c) is not int or c<0:
        raise ValueError("positive binary and nonnegative ternary depth")
    z=critical(s);J=z["J"];D=2**b*3**c
    selected=[(x+1)%D==0 for x in s["states"][:-1]]
    raw=F(sum(selected),J)
    renorm=sum(w for w,on in zip(z["W"],selected) if on)/z["Z"]
    charge=sum(g for g,on in zip(s["gamma"][:-1],selected) if on)/sum(s["gamma"][:-1])
    assert abs(raw-renorm)<=z["time_tv"]<=z["product_tv"]
    r=[e["k"]-1 if e["k"]>=b else 0 for e in s["edges"]]
    raw_i=F(sum(r),J)
    renorm_i=sum(a*w for a,w in zip(r,s["W"][1:]))/z["Z"]
    assert abs(raw_i-renorm_i)<=z["impulse_bound"]
    return dict(b=b,c=c,D=D,raw=raw,critical=renorm,charge=charge,
                raw_impulse=raw_i,critical_impulse=renorm_i,
                tv=z["time_tv"],impulse_bound=z["impulse_bound"])


def rail_clouds(s):
    """Receiving rails with exact executed length, including censored final rail.
    Initial cloud has unit reserve weight; later clouds have local birth d.
    Never include the unexecuted portion of the current rail.
    """
    J=len(s["word"])
    if not J:raise ValueError("nonempty window")
    starts=[0,*[j+1 for j,k in enumerate(s["word"]) if k>=2 and j+1<J]]
    out=[]
    for i,start in enumerate(starts):
        end=starts[i+1] if i+1<len(starts) else J
        y=s["states"][start];a=R.valuation(y+1,2);c=R.valuation(y+1,3)
        t=end-start
        assert 1<=t<=a
        if start:
            prev=s["edges"][start-1];d=prev["d"];p=1-F(2,2**prev["k"])
            assert d>0 and d*(y+1)/p==s["W"][start]
        else:d=F(1);p=None
        assert s["W"][start:end]==[s["W"][start]]*t
        assert s["states"][end-1]+1==F(y+1)*F(3,2)**(t-1)
        if t==a:assert s["word"][end-1]>=2
        else:assert end==J and s["word"][end-1]==1
        out.append(dict(start=start,end=end,receiver=y,a=a,c=c,t=t,d=d,
                        p=p,W=s["W"][start],incoming_rank=0 if not start else s["word"][start-1]))
    assert sum(r["t"] for r in out)==J
    assert sum(r["W"]*r["t"] for r in out)==sum(s["W"][:-1])
    return out


def deep_count(row,b,c):
    lo=max(0,c-row["c"]);hi=min(row["t"]-1,row["a"]-b)
    return max(0,hi-lo+1)


def cloud_census(s,b,c,X=None):
    """Raw, critical and local birth-only replicated occupation."""
    if type(b) is not int or b<1 or type(c) is not int or c<0:
        raise ValueError("native depths")
    if X is not None and (type(X) is not int or X<1):raise ValueError("positive receiver cap")
    rows=rail_clouds(s);J=len(s["word"]);D=2**b*3**c
    raw=low=0;local=crit=F(0);total=F(0)
    for row in rows:
        k=deep_count(row,b,c);raw+=k
        if k:
            assert row["receiver"]+1>=2**(b+c)
        if X is not None and row["receiver"]<=X:low+=k
        local+=row["d"]*k;crit+=row["W"]*k;total+=row["d"]*row["t"]
    direct=sum((x+1)%D==0 for x in s["states"][:-1])
    assert raw==direct
    assert crit/sum(s["W"][:-1])==critical_cells(s,b,c)["critical"]
    distinct=len({row["receiver"] for row in rows})==len(rows)
    gate=None
    if X is not None:
        gate=receiver_lattice_bound(X,b,c)
        # Valid on actual distinct receiver starts, even without equal-time separation.
        if distinct:assert low<=gate["exact_lattice"]
    return dict(J=J,b=b,c=c,raw_count=raw,raw=F(raw,J),critical=crit/sum(s["W"][:-1]),
                local_charge=local,local_total=total,local_mass=local/total,
                low_receiver_count=low if X is not None else None,distinct_receivers=distinct,
                cap=gate)


def receiver_lattice_bound(X,b,c):
    """Exact count bound via summing free-rail offsets at distinct receivers <= X.
    RC cap additionally needs genuine equal-time separation; not asserted by this code.
    """
    if any(type(z) is not int for z in (X,b,c)) or X<1 or b<1 or c<0:
        raise ValueError("positive receiver cap and native depths")
    h=(X+1).bit_length()-1; terms=[]
    for s in range(max(0,h-b+1)):
        modulus=2**(b+s)*3**max(0,c-s)
        terms.append((X+1)//modulus)
    lattice=sum(terms)
    geometric=F(4*(X+1),2**(b+c))-F(2*(X+1),2**b*3**c)
    assert lattice<=geometric
    # Use integer upper bound for dyadic 128 * (2^N)^(.975) without roots.
    N=(X-1).bit_length()
    rc_count=min(X,128*2**(N-N//40))
    rc_cap=rc_count*max(0,h-b+1)
    return dict(X=X,b=b,c=c,exact_lattice=lattice,geometric=geometric,
                rc_conditional=min(lattice,rc_cap),terms=terms)


def local_cloud_tail(s,b,c):
    """RC bound on whole receiving-rail birth measure, including deep joint cell.
    Conditional on equal-time separation of receivers; finite distinct != separated.
    """
    z=cloud_census(s,b,c)
    # y>=2^(b+c)-1 implies floor(log2 y)>=b+c-1.
    m=b+c;q=(m-1)//40
    tail=F(819200*(q+2),2**q)
    init=deep_count(rail_clouds(s)[0],b,c)
    return dict(actual=z["local_charge"],conditional_bound=init+s["x"]*s["A"][-1]*tail,
                tail_reciprocal=tail,initial=init,local_total=z["local_total"])


def vp(n,p):
    if n==0:return None
    k=0
    while n%p==0:n//=p;k+=1
    return k


def rational_v(q,p):
    q=F(q)
    if not q:return None
    return vp(abs(q.numerator),p)-vp(q.denominator,p)


def adelic_vertices(s,primes=(5,7,11,13)):
    """Actual prime-resolved vertex numerator, not a new independent source.
    All finite readouts retain full E,Q,B, and exact 2-adic partial-sum residue.
    """
    primes=tuple(primes)
    if len(set(primes))!=len(primes) or any(type(p) is not int or p<5 or any(p%d==0 for d in range(2,isqrt(p)+1)) for p in primes):
        raise ValueError("distinct primes >=5")
    V=0;rows=[];x0=s["x"];B=(x0+1).bit_length()
    for e in s["edges"]:
        k=e["k"];r=k-1;j=e["j"]
        if r:
            M=2**r-1;v=vp(M,3);unit=M//3**v
            assert v==(1+vp(r,3) if r%2==0 else 0)
            assert unit%2 and unit%3
            assert e["d"]==F(2**(V+1)*M,3**(j+1))
            assert rational_v(e["d"],2)==V+1
            assert rational_v(e["d"],3)==v-(j+1)
            q=unit;factors={}
            for p in primes:
                power=vp(q,p);q//=p**power;factors[str(p)]=power
            if 7 in primes:assert factors["7"]==(1+vp(r//3,7) if r%3==0 else 0)
            assert r<=j+B
            assert 3**v<=3*r
            assert e["d"]*F(1,2**(V+1))*F(3)**(j+1-v)==unit
            # Actual ternary seam at discharge: all carry retained on resonance.
            c=e["source_c"];u=(e["x"]+1)//(2*3**c);num=3**(c+1)*u+M
            assert num==2**r*(e["y"]+1)
            if c+1!=v:assert e["target_c"]==min(c+1,v)
            else:assert e["target_c"]>=v
            rows.append(dict(j=j,k=k,r=r,V_before=V,v2=V+1,v3=v-j-1,unit=unit,
                             prime_caps=factors,unread_prime_part=q,E=e["E"],Q=e["Q"],
                             c_before=c,c_after=e["target_c"],resonant=c+1==v,ternary_numerator=num))
        V+=k
        # W_(j+1) is Q-unit times P*(y+1), exact root of the 2-adic sum.
        D=F(e["B"],e["Q"]);assert D==s["W"][j+1]-(x0+1)
        assert rational_v(D+x0+1,2)==V+R.valuation(e["y"]+1,2)
    return rows


def cloud_moment(s):
    """Exact exponential-in-rail-length test (floor exponent is a rational proxy).
    Conditional on RC equal-time separation; all local reproduction counted.
    """
    rows=rail_clouds(s)
    moment=sum(r["d"]*r["t"]*2**(r["a"]//80) for r in rows)
    initial=rows[0]["t"]*2**(rows[0]["a"]//80)
    return dict(moment=moment,initial=initial,
                conditional_bound=initial+13107200*s["x"]*s["A"][-1])


def native_certificate(h,blocks,b,c,X,verify=False):
    """Full native macro receipts plus raw high-receiver carried precision bound."""
    s=DG.native_history(h,blocks,verify)
    z=cloud_census(s,b,c,X);funded=s["macro"]["executed_funded"]
    budget=s["macro"]["initial_bits"]+s["macro"]["L0"]
    assert funded<=budget
    lower=max(0,z["raw_count"]-z["low_receiver_count"]-funded)
    # Lattice test requires distinct receivers only; separated RC hypothetical.
    gate=z["cap"]
    lattice_lower=max(0,z["raw_count"]-gate["exact_lattice"]-budget)
    rc_lower=max(0,z["raw_count"]-gate["rc_conditional"]-budget)
    if z["distinct_receivers"]:assert lower>=lattice_lower
    return dict(h=h,blocks=blocks,J=z["J"],end=s["states"][-1],
                funded=funded,funded_budget=budget,q_final=s["macro"]["q_final"],
                deep=z["raw_count"],low=z["low_receiver_count"],actual_carried_high_lower=lower,
                distinct=z["distinct_receivers"],lattice_lower=lattice_lower,
                rc_conditional_lower=rc_lower,raw=z["raw"],critical=z["critical"])


def suffix_carry(s,m,verify=False):
    """Retrospective 3-adic carry in moving integer chart; exact 2-adic sum contact."""
    if type(m) is not int or m<1:raise ValueError("positive aperture")
    P=s["compiled"]["P"];Q=s["compiled"]["Q"];B=s["compiled"]["B"]
    suffix=sum(3**i*e["E"] for i,e in enumerate(reversed(s["edges"][-m:])))
    assert (suffix-B)%3**m==0
    j=len(s["word"]);V=P.bit_length()-1
    S=F(B,Q)
    depth=V+R.valuation(s["states"][-1]+1,2)
    inv,_=N.newton_inverse(Q,2,depth)
    recovered=(-B*inv)%(2**depth)
    assert recovered==(s["x"]+1)%(2**depth)
    assert S==s["W"][-1]-s["W"][0]
    if verify:
        for v in (B,Q,P,suffix,recovered):
            assert R.exact_port(v)["decoded"]==v
    return dict(J=j,depth2=depth,source_shifted_residue=recovered,depth3=m,
                suffix=suffix,carry3=B%3**m,partial=S)


def jet_memory(s,m):
    """m independent birth lines conditioned on all being born by occurrence j.
    Exact all-order acceptance, no expansion over m-tuples needed.
    """
    if type(m) is not int or m<1:raise ValueError("positive jet order")
    z=critical(s);J=z["J"];w=z["W"];M=z["last"]
    Z=sum(v**m for v in w)
    eps=1-Z/(J*M**m)
    tv=sum(abs(v**m/Z-F(1,J)) for v in w)/2
    assert z["product_tv"]<=eps<=min(F(1),m*z["product_tv"])
    assert tv<=eps
    plateau=sum(v==M for v in w)
    return dict(m=m,J=J,product_tv=eps,time_tv=tv,max_plateau=plateau,
                infinite_order_time_tv=1-F(plateau,J))
