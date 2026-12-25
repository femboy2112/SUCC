"""Exact marked interval/contact and oriented-pair witnesses. Logs are diagnostics."""
import importlib.util
import json
import hashlib
import math
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from observational_succ.duck_bbp import tail_interval, forcing
spec=importlib.util.spec_from_file_location("gi",Path(__file__).resolve().parent.parent/"principia_geometriae_ignoti/probe.py")
gi=importlib.util.module_from_spec(spec)
spec.loader.exec_module(gi)
b=16


def floor(x):
    return x.numerator//x.denominator


def ceil(x):
    return -floor(-x)


def power_floor(n):
    L,M=0,1
    while M*b<=n:
        L+=1; M*=b
    return L,M


def contacts(lo,hi,rho):
    assert lo<=hi and 0<rho<F(1,2)
    possible=ceil(lo-rho)<=floor(hi+rho)
    certain=ceil(hi-rho)<=floor(lo+rho)
    assert not certain or possible
    return int(certain),int(possible)


def correction(J):
    a=8*J+1
    parts=[F(w,a*(a+d)) for d,w in ((3,6),(4,4),(5,5))]
    assert sum(parts)==forcing(J+1)
    u=[x/sum(parts) for x in parts]
    d=[3,4,5]
    C1=F(8,15)*sum(w*(F(1,a)+F(1,a+v)) for w,v in zip(u,d))
    C2=F(64*17,225)*sum(w*(F(1,a*a)+F(1,a*(a+v))+F(1,(a+v)**2)) for w,v in zip(u,d))
    return C1,C2


def exact_word(lo,hi,Q):
    a=floor(Q*lo)
    assert a==floor(Q*hi),"fine source interval hits grid seam"
    return a%Q


def count_words(words,Q):
    c=Counter(words)
    return [c[i] for i in range(Q)]


def l1_uniform(counts):
    n=sum(counts)
    Q=len(counts)
    return sum(abs(F(v,n)-F(1,Q)) for v in counts)


def difference_law(words,Q):
    c=Counter((y-x)%Q for i,x in enumerate(words) for y in words[i+1:])
    return [c[v] for v in range(Q)]


def partition(n,h):
    return [(v*n//h,(v+1)*n//h) for v in range(h)]


def log_product(p):
    return math.log(p.numerator)-math.log(p.denominator)


def entropy_deficit(counts,Q):
    n=sum(counts)
    return math.log(Q/n)+sum(c*math.log(c)/n for c in counts if c)


def check_cohorts(wordsL,wordsr,plus,L,r,Q,h):
    n=len(wordsL); cohorts=partition(n,h)
    assert n>=2*h and L>=r>=1
    # Independently check the native complete rectangular pair factorization.
    qr=b**r
    assert all(a//b**(L-r)==c for a,c in zip(wordsL,wordsr))
    counts=[count_words(wordsr[i:j],qr) for i,j in cohorts]
    deltas=[l1_uniform(c) for c in counts]
    avg=sum(F(j-i,n)*d for (i,j),d in zip(cohorts,deltas))
    same=F(sum((j-i)*(j-i-1) for i,j in cohorts),n*(n-1))
    qcounts=difference_law(wordsr,qr)
    delta=l1_uniform(qcounts)
    exact_bound=2*same+F(n,n-1)*avg**2
    assert delta<=exact_bound
    rectangle=[0]*qr
    for v,p in enumerate(counts):
        for u in range(v):
            for a,x in enumerate(counts[u]):
                for c,y in enumerate(p):
                    rectangle[(c-a)%qr]+=x*y
    for i,j in cohorts:
        inside=difference_law(wordsr[i:j],qr)
        rectangle=[x+y for x,y in zip(rectangle,inside)]
    assert rectangle==qcounts
    Ds=[]
    for i,j in cohorts:
        loads=count_words(wordsL[i:j],Q)
        dv=entropy_deficit(loads,Q)
        assert dv<=math.log(Q/(j-i))+1+sum(math.log(1+c) for c in plus[i:j])/(j-i)+1e-10
        # Rank-product test using exact integer comparison, with e<3.
        power=math.prod(c**c for c in loads if c)
        ranks=math.prod(1+c for c in plus[i:j])
        assert power<=3**(j-i)*ranks
        Ds.append(dv)
    S=sum(math.log(1+c) for c in plus)/n
    Dstar=1+math.log(2*h)+S
    f=L//r
    theorem=(math.sqrt(2*Dstar/f)+2*h*L/n)
    assert float(avg)<=theorem+1e-10
    theoremDelta=2*float(same)+n/(n-1)*theorem**2
    return dict(h=h,r=r,same=same,average_l1=avg,exact_bound=exact_bound,
                theorem_bound_rounded=theoremDelta,actual_delta=delta,
                D_cohorts_rounded=Ds,counts=counts,pair_counts=qcounts)


def modes(counts,ell):
    m0=b**(ell+1); assert len(counts)==m0
    n=sum(counts); num=0
    ledger=[]
    for v in range(b**ell):
        ns=[counts[a*b**ell+v] for a in range(b)]
        mass=sum(ns)
        if not mass:
            ledger.append(dict(v=v,n=0))
            continue
        c=[F(a)-F(b-1,2) for a in range(b)]
        val=[x*x-gi.SIG2 for x in c]
        mc=sum(x*y for x,y in zip(c,ns))/mass
        mv=sum(x*y for x,y in zip(val,ns))/mass
        M=mc*mc/gi.SIG2+mv*mv/gi.TAU2
        chi=sum((F(b*x,mass)-1)**2 for x in ns)/b
        assert chi>=M
        num+=F(mass,n)*M
        ledger.append(dict(v=v,n=mass,counts=ns,mean_c=mc,mean_v=mv,M=M,unprojected=chi-M))
    assert num<=14*l1_uniform(counts)
    return num,ledger


def native(B,k,hostile=False):
    assert B>=128
    n=B; L,M=power_floor(n)
    m,r,U,V,delta,G,D=gi.rows(2*B,k)
    # Deeper independent finite interval, including future r-words after shell.
    qden=b**(2*B+k+10+gi.ceil_log(B))+1
    A0,A1=tail_interval(0,2*B+k+L+24)
    shift=F(floor(-((A0+A1)/2)*qden),qden) if hostile else F()
    if hostile:
        assert shift.denominator%2 and max(abs(A0+shift),abs(A1+shift))<F(2,qden)
    A0+=shift; A1+=shift
    Q=b*M
    qcoarse=b**min(2,L)
    wordsL=[exact_word(m*b**i*A0,m*b**i*A1,M) for i in range(B,2*B)]
    wordsFine=[exact_word(m*b**i*A0,m*b**i*A1,Q) for i in range(B,2*B)]
    wordsr=[a//(M//qcoarse) for a in wordsL]
    plus=[];minus=[];rows=[];uncertain=0;true_contacts=0;crt_checks=0
    counts={model:[0]*qcoarse for model in ("true","upper","corrected")}
    flips={model:0 for model in counts}
    rho=F(1,M); emax=F(); span=F()
    for j in range(B,2*B):
        J=D[j]
        C1,C2=correction(J)
        raw_center=V[J]/b**J+shift
        low=U[J]/b**J+delta[J]*max(F(),1-C1)+shift
        high=U[J]/b**J+delta[J]*min(F(1),1-C1+C2)+shift
        assert low<=A0<=A1<=high<=raw_center
        flags=[]; nplus=nminus=0
        rowq=m*(b**j-b**B)
        emax=max(emax,rowq*(raw_center-low))
        span=max(span,rowq*(high-low))
        assert rowq*(high-low)<=F(64,B*B)
        if j>B:
            # Keep exact CRT at one marked witness per row, all others losslessly
            # reconstructible from the raw center and literal q formula.
            pp=rowq*raw_center
            base=rowq*V[J]/b**J
            old=gi.crt(base)
            new=gi.crt(pp)
            assert old[:2]==new[:2]
            crt_checks+=1
        else:
            old=new=None
        for i in range(B,j):
            q=m*(b**j-b**i)
            lo,hi=q*low,q*high
            assert hi-lo<=F(64,B*B)
            certain,possible=contacts(lo,hi,rho)
            # Independent deeper enclosure calibrates both flags.
            tc,tp=contacts(q*A0,q*A1,rho)
            assert tc==tp and certain<=tc<=possible
            if wordsL[i-B]==wordsL[j-B]:
                assert possible
            if wordsFine[i-B]==wordsFine[j-B]:
                assert certain
            true_contacts+=tc
            flags.append("1" if certain else "?" if possible else "0")
            nplus+=possible; nminus+=certain
            uncertain+=possible-certain
            labels={"true":exact_word(q*A0,q*A1,qcoarse),
                    "upper":floor(qcoarse*q*raw_center)%qcoarse,
                    "corrected":floor(qcoarse*lo)%qcoarse}
            quant=(wordsr[j-B]-wordsr[i-B])%qcoarse
            for model,label in labels.items():
                counts[model][label]+=1
                flips[model]+=label!=quant
        plus.append(nplus);minus.append(nminus)
        if j+1<2*B:
            e=D[j+1]-J
            assert e in (0,1)
            nextcenter=V[J+e]/b**(J+e)+shift
            H=m*F(b**j,b**J)*G[J] if e else F()
            assert m*b**(j+1)*nextcenter==b*(m*b**j*raw_center)-H
        rows.append(dict(j=j,J=J,U=U[J],r=r[J],next_r=r[J+1],delta=delta[J],
                         signed_poles=[F(w,8*J+a) for a,w in ((1,4),(4,-2),(5,-1),(6,-1))],
                         Gamma=G[J],V=V[J]+b**J*shift,C1=C1,C2=C2,center=raw_center,
                         lo=low,hi=high,flags="".join(flags),old_crt=old,new_crt=new))
    if hostile:
        assert minus==plus==list(range(B))
    Pplus=math.prod(1+c for c in plus); Pminus=math.prod(1+c for c in minus)
    # Exact rational weaker check using e<3; sharper bound follows from proof.
    assert F(Pplus,Pminus)<=(3*(F(Q,n)+51))**n
    fine_loads=count_words(wordsFine,Q)
    ranks=math.prod(math.factorial(c) for c in fine_loads)
    assert ranks<=Pminus
    DQ=entropy_deficit(fine_loads,Q)
    Splus=math.log(Pplus)/n;Sminus=math.log(Pminus)/n
    assert DQ<=math.log(Q/n)+1+Sminus+1e-10
    assert Splus-DQ<=math.log(1+51*n/Q)+1e-10
    cohorts=[check_cohorts(wordsL,wordsr,plus,L,min(2,L),M,h) for h in (2,4)]
    result={}
    for model,eps in (("true",F()),("upper",emax),("corrected",span)):
        bound=cohorts[0]["exact_bound"]
        assert l1_uniform(counts[model])<=cohorts[0]["actual_delta"]+F(2*flips[model],n*(n-1)//2)
        model_results={}
        for ell in range(min(2,L)):
            m0=b**(ell+1)
            compressed=[sum(counts[model][s:s+qcoarse//m0]) for s in range(0,qcoarse,qcoarse//m0)]
            Jstrip=min(qcoarse,m0*(2*ceil(1+qcoarse*eps)+1))
            Dpair=min(F(2),2*bound+F(2*Jstrip,qcoarse))
            actual=l1_uniform(compressed)
            assert actual<=Dpair
            mm,ledger=modes(compressed,ell)
            assert mm<=14*Dpair
            model_results[str(ell)]=dict(counts=compressed,l1=actual,Dpair=Dpair,M=mm,moment_ledger=ledger,
                                      boundary_grid_count=Jstrip)
        result[model]=dict(finest_flips=flips[model],bins=model_results)
    return dict(B=B,k=k,L=L,M=M,hostile=hostile,seed=shift,completed_interval=[A0,A1],
                plus=plus,minus=minus,prod_plus=Pplus,prod_minus=Pminus,
                true_contacts=true_contacts,undecided=uncertain,crt_checks=crt_checks,
                max_interval_width=span,max_upper_error=emax,Splus_rounded=Splus,Sminus_rounded=Sminus,
                fine_words=wordsFine,fine_loads=fine_loads,cohorts=cohorts,moments=result,rows=rows)


def controls():
    # Balanced vs locked; independent exact cross-convolution arithmetic
    # where the measured-cohort bound is nonvacuous.
    # Eulerian order-two de Bruijn cycle (each directed symbol pair once).
    stack=[0]; next_edge=[0]*b; circuit=[]
    while stack:
        u=stack[-1]
        if next_edge[u]<b:
            v=next_edge[u]; next_edge[u]+=1; stack.append(v)
        else:
            circuit.append(stack.pop())
    digits=list(reversed(circuit))
    cycle=[b*x+y for x,y in zip(digits,digits[1:])]
    assert len(cycle)==256 and len(set(cycle))==256
    uniform_words=cycle*4
    lock=[0]*1024
    x=difference_law(uniform_words,256)
    y=difference_law(lock,256)
    c=check_cohorts(uniform_words,uniform_words,list(range(1024)),2,2,256,4)
    assert c["average_l1"]==0 and c["actual_delta"]<=c["exact_bound"]<1
    assert l1_uniform(y)>F(19,10)
    # Calibrated boundary cases: possible-only, certain, absent; shift/wrap.
    assert contacts(F(99,100),F(101,100),F(1,16))==(1,1)
    assert contacts(F(106,100),F(107,100),F(1,16))==(0,1)
    assert contacts(F(107,100),F(108,100),F(1,16))==(0,0)
    assert contacts(F(-1,100),F(1,100),F(1,16))==(1,1)
    return dict(nonvacuous_exact_cohort=c,uniform_oriented_delta=l1_uniform(x),locked_delta=l1_uniform(y))


def run():
    return dict(scope="exact finite witnesses; rounded log diagnostics; no asymptotic estimate",
                native=[native(128,1),native(256,2),native(128,1,True)],
                controls=controls(),
                encoding="row center, signed source interval and q=m*(16^j-16^i) losslessly determine every raw pair, CRT limb and winding; flag string ordered by i=B,...,j-1")


def encode(value):
    return json.dumps(value,default=str,sort_keys=True,separators=(",",":"))


def compact(full):
    # Exact factorized archive. All omitted large fields are deterministic from
    # literal source and seed; hash each full row to detect reconstruction drift.
    result=json.loads(encode(full))
    result["complete_receipt_sha256"]=hashlib.sha256((encode(full)+"\n").encode()).hexdigest()
    for item in result["native"]:
        oldrows=item["rows"]
        item["anchors"]=[oldrows[i] for i in sorted({0,len(oldrows)//2,len(oldrows)-1})]
        item["rows"]=[
            {**{key:row[key] for key in ("j","J","r","next_r","signed_poles","Gamma","C1","C2","flags")},
             "full_row_sha256":hashlib.sha256(encode(row).encode()).hexdigest()}
            for row in oldrows]
    result["archive_note"]="Factorized exact witness. Run without --compact to reconstruct full rational row fields, every CRT witness and original winding; hashes verify each row and complete receipt. No source mark is treated as zero."
    return result


if __name__=="__main__":
    value=run()
    print(encode(compact(value) if "--compact" in sys.argv else value))
