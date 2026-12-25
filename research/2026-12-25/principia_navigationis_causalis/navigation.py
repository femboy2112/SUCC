"""NAVIGATIONIS: exact raw BBP conductor navigation and cofactor block gates.

Synthetic shadow edits are flagged; they are NOT part of the literal source.
No floating point is used for certificates.
"""
from fractions import Fraction as F
from math import lcm, floor
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("nav_viator",HERE.parent/"principia_viatoris/bridge.py")
V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)
I,D,B,SRC=V.I,V.D,V.B,V.SRC
S= D.S
def nearest(x):
    return floor(x+F(1,2))

def addresses(n):
    return (2*n-1,4*n-1,8*n-7,8*n-3)

def journal(N,edits=None):
    """Independent rational and integer-cofactor recurrences, literal lane marks."""
    edits=edits or {}
    if any(not 1<=s<=N for s in edits):raise ValueError("edit outside horizon")
    rows=[dict(n=0,H=1,theta=F(),m=0,k=0,raw=F(),event=False,
               birth=1,carry=0,force=F(),edit=F(),ports={})]
    for n in range(1,N+1):
        old=rows[-1];H=lcm(old["H"],2*n-1);lam=H//old["H"]
        literal=SRC.forcing(n);delta=F(edits.get(n,0));r=literal+delta
        assert sum(F(c,8*n-7+off) for off,c in V.LANES)==literal
        assert literal.denominator%2==1
        # Structural superset: even lanes have already sewn dyadic cancellation.
        odd=addresses(n);ports={d:V.factors(d) for d in odd if H%d}
        event=lam!=1 or bool(ports)
        L=B*lam;v=L*old["theta"]+H*r
        theta=v%1;c=floor(v)
        m=L*old["m"]+c;k=(L*old["k"]+c)%H
        raw=B*old["raw"]+r
        assert H*raw==m+theta and m%H==k and raw%1==(k+theta)/H
        if not event and delta==0:
            assert H*literal==int(H*literal)
            assert theta==(B*old["theta"])%1
            assert c==H*literal+floor(B*old["theta"])
        if lam>1:
            assert len(V.factors(lam))==1 and k%lam==c%lam
        rows.append(dict(n=n,H=H,theta=theta,m=m,k=k,raw=raw,
            event=event,birth=lam,carry=c,force=literal,edit=delta,ports=ports))
    return rows

def residual_ports(n,rows):
    """Independent per-lane residual CRT on H_n U_n. No previous raw state input."""
    H=rows[n]["H"];parts={};wrap=F()
    for t in range(1,n+1):
        for off,c in V.LANES:
            d=8*t-7+off
            v=F(H*c*B**(n-t),d)
            for p in V.factors(v.denominator):
                parts[p]=(parts.get(p,F())+V.G.DG.project_primary(v,p))%1
            wrap+=v
    assert sum(parts.values(),F())%1==wrap%1==rows[n]["theta"]
    for p,x in parts.items():
        assert x.denominator<= (9 if p==3 else (1 if p==2 else p))
    return dict(n=n,H=H,ports=parts,theta=wrap%1,winding=wrap-wrap%1)

def box_means(phases):
    return D.avg([I.unit(x) for x in phases])

def box_abs2(z):
    def sq(lo,hi):
        return (0 if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi))
    a,b=sq(z[0],z[1]);c,d=sq(z[2],z[3])
    return max(F(),F(a+c,S*S)),min(F(1),F(b+d,S*S))

def intersect_interval(a,b):
    z=max(a[0],b[0]),min(a[1],b[1])
    assert z[0]<=z[1];return z

def block_report(rows,n,L,h,m=3):
    """Keep cofactor, exact tail aperture, event status, phase and word errors."""
    if L<1 or h==0 or n<1 or n+L>len(rows):raise ValueError("bad block")
    r=rows[n];H=r["H"];x=F(r["k"],H)
    shifts=[h*B**j*x for j in range(L)]
    z=box_means(shifts);e2=box_abs2(z)
    # Independent pair expansion, diagonal L/L^2, off-diagonal real values.
    pairs=[I.unit(h*(B**k-B**j)*x) for j in range(L) for k in range(j+1,L)]
    pair=(F(1,L)+F(2,L*L*S)*sum(y[0] for y in pairs),
          F(1,L)+F(2,L*L*S)*sum(y[1] for y in pairs))
    e2=intersect_interval(e2,pair)
    lo,hi=SRC.tail_interval(n,L+6)
    g=r["raw"]+(lo+hi)/2
    target=D.pad(box_means([h*B**j*g for j in range(L)]),
                 7*abs(h)*B**(L-1)*(hi-lo)/2)
    cap=7*abs(h)*B**(L-1)*(F(1,H)+SRC.tail_budget(n))
    D.intersect(target,D.pad(z,cap))
    good=not any(rows[t]["event"] for t in range(n+1,n+L))
    digits=B**(L+m);word=floor(digits*x);coarse=F(word,digits)
    wordbox=box_means([h*B**j*coarse for j in range(L)])
    coarse_cap=F(7*abs(h),B**(m+1))
    D.intersect(z,D.pad(wordbox,coarse_cap))
    assert 0<=word<digits
    # Exact plateau carry including all nonbirth ticks.
    flow=[]
    if good:
        state=r["m"]+r["theta"]
        for t in range(n+1,n+L):
            assert rows[t]["H"]==H
            state=B*state+H*rows[t]["force"]+H*rows[t]["edit"]
            assert state==rows[t]["m"]+rows[t]["theta"]
            flow.append(rows[t]["carry"])
    return dict(n=n,L=L,h=h,H=H,k=r["k"],theta=r["theta"],good=good,
        phase=z,energy=e2,pair_energy=pair,target=target,cap=cap,
        word=word,word_digits=L+m,wordbox=wordbox,word_cap=coarse_cap,
        plateau_carries=flow,ideal_energy=F(1,L) if H>abs(h)*(B**(L-1)-1) else None)

def shell(rows,start,count,L,h,m=3):
    b=[block_report(rows,n,L,h,m) for n in range(start,start+count)]
    good=[x for x in b if x["good"]];bad=len(b)-len(good)
    E=tuple(sum((x["energy"][i] for x in good),F())/count for i in range(2))
    full=tuple(sum((x["energy"][i] for x in b),F())/count for i in range(2))
    events=[n for n in range(start+1,start+count+L-1) if rows[n]["event"]]
    assert bad<=min(count,(L-1)*len(events))
    # Exact word grouping and signed departure from a synthetic uniform word grid.
    M=B**(L+m);hist={}
    for x in good:hist[x["word"]]=hist.get(x["word"],0)+1
    grouped={w:box_abs2(box_means([F(h*B**j*w,M) for j in range(L)])) for w in hist}
    word_energy=tuple(sum((hist[w]*grouped[w][i] for w in hist),F())/count for i in range(2))
    direct_word=tuple(sum((box_abs2(x["wordbox"])[i] for x in good),F())/count for i in range(2))
    intersect_interval(word_energy,direct_word)
    collisions=sum(h*(B**j-B**i)%M==0 for i in range(L) for j in range(L))
    ideal=F(len(good)*collisions,count*L*L)
    # no conditional renormalization: unknown/not-good response mass is explicit
    return dict(word_histogram=hist,word_energy=word_energy,word_ideal=ideal,
        word_discrepancy=tuple(y-ideal for y in word_energy),start=start,count=count,L=L,h=h,good=len(good),bad=bad,
        event_clocks=events,missing_mass=F(bad,count),good_energy=E,all_energy=full,
        ideal_good_energy=F(len(good),count*L),error_cap=max(x["cap"] for x in b),
        start_reports=b)

def fiber_energy(H,L,h):
    """Finite *synthetic* uniform-k fiber calibration by root orthogonality."""
    if H<1 or L<1:raise ValueError("bad fiber")
    collisions=[(j,k) for j in range(L) for k in range(L)
                if h*(B**k-B**j)%H==0]
    exact=F(len(collisions),L*L)
    boxes=[box_abs2(box_means([F(h*B**j*k,H) for j in range(L)])) for k in range(H)]
    direct=tuple(sum((z[i] for z in boxes),F())/H for i in range(2))
    assert direct[0]<=exact<=direct[1]
    return dict(H=H,L=L,h=h,collisions=collisions,exact=exact,direct=direct)

def choose_edit(rows,s,a,L):
    """One rational, nonbirth edit selected by a certified true-tail interval."""
    if s<2 or rows[s]["birth"]!=1 or a<1 or L<1:raise ValueError("not nonbirth")
    n=s+a;H=rows[s]["H"]
    lo,hi=SRC.tail_interval(n,L+a+8)
    midpoint=rows[n]["raw"]+(lo+hi)/2
    d=nearest(F(H,B**a)*(nearest(midpoint)-midpoint))
    delta=F(d,H)
    cap=B**(L-1)*(F(B**a,2*H)+(hi-lo)/2)
    assert abs(delta)<=F(1,2*B**a)+F(1,2*H)
    price_lower=max(F(),F(H,B**a)*abs(midpoint-nearest(midpoint))-F(1,2))
    assert abs(d)>=price_lower
    return dict(s=s,a=a,L=L,n=n,H=H,d=d,delta=delta,cap=cap,
                conductor_price=abs(d),price_lower=price_lower,
                target_integer=nearest(midpoint),target_interval=(rows[n]["raw"]+lo,rows[n]["raw"]+hi))

def mutation(s,a,L,h=1,prior=None):
    """One edit; all later normalized marks and birth digits exactly agree."""
    prior=prior or {}
    N=s+a+L+3;native=journal(N);before=journal(N,prior)
    e=choose_edit(before,s,a,L);delta=e["delta"]
    edits={**prior,s:delta};after=journal(N,edits)
    for t in range(N+1):
        x,y=before[t],after[t]
        assert x["theta"]==y["theta"] and x["H"]==y["H"] and x["event"]==y["event"]
        assert y["carry"]-x["carry"]==(e["d"] if t==s else 0)
        if x["birth"]>1:assert x["k"]%x["birth"]==y["k"]%x["birth"]
        if t>=s:
            assert y["raw"]-x["raw"]==B**(t-s)*delta
        else:assert x["raw"]==y["raw"]
    n=e["n"];a0=block_report(before,n,L,h);a1=block_report(after,n,L,h)
    protected=[]
    for t in (s,n,n+L-1):
        ps=[p for p in range(2*t+1,8*t+1) if p>5 and
            ((p%4==1 and p>2*(t+1)) or (p%4==3 and 3*p>8*t+6 and p<=4*t))
            and V.factors(p)=={p:1}]
        for p in ps:
            assert V.G.DG.project_primary(before[t]["raw"],p)==V.G.DG.project_primary(after[t]["raw"],p)
        protected.append(dict(t=t,primes=ps))
    # Validate the mutated *current* completed phase by original analytic tail;
    # single edit lies in the past. Future edits in the theorem billed separately.
    lo,hi=SRC.tail_interval(n,L+a+8)
    z=after[n]["raw"]+(lo+hi)/2
    v=box_means([h*B**j*z for j in range(L)])
    v=D.pad(v,7*abs(h)*B**(L-1)*(hi-lo)/2)
    D.intersect(v,D.pad(D.ONE,7*abs(h)*e["cap"]))
    return dict(edit=e,native=a0,mutant=a1,mutant_completed=v,mutant_completed_energy=box_abs2(v),
                mutant_short_cofactor=block_report(after,n,min(2,L),h),
                all_anchors_equal=True,all_birth_digits_equal=True,
                changed_carries=[s],protected_prime_checks=protected,prior_edits=prior,
                native_literal_force=native[s]["force"],edited_force=after[s]["force"]+after[s]["edit"])

def bridge_gate(start,count,first_age,width,h,L):
    """Actual VI-07 finite heads, masked by the SAME raw structural journal."""
    z=V.heterodyne(start,count,first_age,width,h)
    rows=journal(start+count+L)
    yes=[x for x in z["rows"] if not any(rows[t]["event"] for t in range(x["n"]+1,x["n"]+L))]
    no=[x for x in z["rows"] if x not in yes]
    C=F(B*B+1,6*B*B)
    def report(bank):
        known=D.scale(I.sum_boxes([r["signed_known"] for r in bank]) if bank else D.ZERO,F(1,count))
        err=C*z["tail"]*F(len(bank),count)
        return dict(count=len(bank),known=known,completed=D.pad(known,err),tail_debt=err)
    a,b=report(yes),report(no)
    whole=D.intersect(I.add(a["completed"],b["completed"]),z["means"]["signed_completed"])
    cap=C*F(len(no),count)
    D.intersect(b["completed"],D.pad(D.ZERO,cap))
    return dict(start=start,count=count,L=L,h=h,good=a,bad=b,whole=whole,
                missing_mass=F(len(no),count),bad_cap=cap,tail=z["tail"],
                raw_head_bank=z)
