"""Finite exact observer/current controls; no selected asymptotic inference.

The source, transitions, partitions, formal phase identities and controls use
integers/Fraction. Complex measured energies of authentic finite charts are
explicitly floating diagnostics, not certificates for an asymptotic bound.
"""

from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import cos, sin, pi, isqrt
from pathlib import Path
import importlib.util
import json


def source(n):
    return F(60, 8*n-7)-F(15, 8*n-3)-F(15*(3*n-1), (2*n-1)*(4*n-1))


def source_four(n):
    return 15*(F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2))


def primary(x, p):
    q, power = x.denominator, 1
    while q % p == 0:
        q //= p
        power *= p
    return F(x.numerator*pow(q, -1, power) % power, power)


def primes(bound):
    bits = bytearray([1])*(bound+1)
    bits[:2] = b"\x00\x00"
    for p in range(2, isqrt(bound)+1):
        if bits[p]:
            bits[p*p:bound+1:p] = b"\x00"*((bound-p*p)//p+1)
    return [p for p in range(2, bound+1) if bits[p]]


def residue(x, m):
    return x.numerator*pow(x.denominator, -1, m) % m


def chart(B):
    nmax, r, binary, modulus = 2*B+1, F(0), 0, 16**B
    local = {3:F(0), 5:F(0)}
    for n in range(1, nmax+1):
        g=source(n)
        assert g==source_four(n)
        r=16*r+g
        binary=(16*binary+residue(g, modulus)) % modulus
        for p in local:
            local[p]=(16*local[p]+primary(g,p)) % 1
    assert binary==residue(r,modulus)
    ports={p:primary(r,p) for p in primes(8*nmax) if r.denominator % p==0}
    for p in local: assert ports[p]==local[p]
    omitted=sum((x for p,x in ports.items() if p not in (3,5)),F(0))
    word=residue(r-omitted,modulus)
    aa,ff={},{}
    for t in range(1,B+1):
        aa[t]=sum((F(x.numerator*pow(16,-t,x.denominator) % x.denominator,
                       x.denominator) for p,x in ports.items() if p in (3,5)),F(0)) % 1
        ff[t]=F(word % 16**t,16**t)
        assert (r/16**t-aa[t]-ff[t]-omitted/16**t) % 1==0
    return aa,ff,ports,dict(B=B,N=nmax,
        terminal_sha256=sha256(f"{r.numerator}/{r.denominator}".encode()).hexdigest(),
        source_formula_checks=nmax,binary_replay_steps=nmax,
        primary_replay_steps=2*nmax,exact_phase_transport=B)


def input_at(ports, precision, t):
    out=[]
    for p,l in zip((3,5),precision):
        q=p**l
        assert q<=ports[p].denominator
        out.append(ports[p].numerator*pow(16,-t,q) % q)
    return tuple(out)


def period(precision):
    return 3**max(0,precision[0]-1)*5**max(0,precision[1]-1)


def transition(q, inp, size, mode):
    if mode==0: return (q+1+inp[0]+2*inp[1]) % size
    if mode==1: return (q*q+inp[0]+2*inp[1]+1) % size
    if mode==2: return max(0,q-1)
    raise AssertionError('unknown fixed transition table')


def cycles(ports, precision, start, initial, size, mode):
    T=period(precision)
    block=[input_at(ports,precision,start+i) for i in range(T)]
    assert all(input_at(ports,precision,start+i+T)==x for i,x in enumerate(block))
    seen={}; q=initial
    while q not in seen:
        seen[q]=len(seen)
        for inp in block: q=transition(q,inp,size,mode)
    mu=seen[q]; m=len(seen)-mu
    assert mu+m<=size and m>=1
    return mu*T,m*T,mu,m


def realize(ports,precision,B,size,cuts,mode=0):
    assert cuts[0]==1 and cuts[-1]==B+1
    full, observed, gamma={}, {}, {}
    rows=[]
    for j,(start,stop) in enumerate(zip(cuts,cuts[1:])):
        q=(size-1+j) % size
        thismode=(mode+j) % 3
        a,P,mu,m=cycles(ports,precision,start,q,size,thismode)
        for t in range(start,stop):
            inp=input_at(ports,precision,t)
            full[t]=(j,q,inp)
            observed[t]=(j,q % 2,inp[0] % 3)
            gamma[t]=(j,'transient',t) if t<start+a else (j,'cycle',(t-start-a)%P)
            q=transition(q,inp,size,thismode)
        rows.append(dict(start=start,stop=stop,transient=a,period=P,
                         cycle_preperiod=mu,cycle_length=m,rule=thismode))
    witness={}
    for t in range(1,B+1):
        assert gamma[t] not in witness or witness[gamma[t]]==full[t]
        witness[gamma[t]]=full[t]
    return observed,gamma,rows


def cells(labels):
    out=defaultdict(list)
    for t,label in labels.items(): out[label].append(t)
    return list(out.values())


def add(poly,phase,coefficient):
    phase %= 1
    poly[phase] += coefficient
    if not poly[phase]: del poly[phase]


def monomial(phase):
    return {phase % 1:F(1)}


def psub(a,b):
    out=defaultdict(F,a)
    for x,v in b.items(): add(out,x,-v)
    return dict(out)


def multiply(a,b,conjugate_second=False):
    out=defaultdict(F)
    for x,u in a.items():
        for y,v in b.items(): add(out,x-y if conjugate_second else x+y,u*v)
    return dict(out)


def projected(signal,labels):
    out={}
    for group in cells(labels):
        poly=defaultdict(F)
        for t in group: add(poly,signal[t],F(1,len(group)))
        for t in group: out[t]=dict(poly)
    return out


def average_product(x,y,B,conjugate_second=False):
    out=defaultdict(F)
    for t in range(1,B+1):
        for phase,c in multiply(x[t],y[t],conjugate_second).items(): add(out,phase,c/B)
    return dict(out)


def formal_projection_checks(A,Z,labels,gamma,B):
    pa,pg=projected(A,labels),projected(A,gamma)
    pf=projected(Z,labels)
    a={t:monomial(A[t]) for t in A}
    f={t:monomial(Z[t]) for t in Z}
    qa={t:psub(a[t],pa[t]) for t in A}
    qf={t:psub(f[t],pf[t]) for t in Z}
    gap={t:psub(pg[t],pa[t]) for t in A}
    left=psub(average_product(pg,pg,B,True),average_product(pa,pa,B,True))
    right=average_product(gap,gap,B,True)
    assert left==right
    original=average_product(a,f,B)
    visible=average_product(pa,pf,B)
    residual=average_product(qa,qf,B)
    assert psub(original,visible)==residual
    assert not average_product(pa,qf,B)
    assert not average_product(qa,pf,B)
    fenergy=average_product(f,f,B,True)
    assert fenergy=={F(0):F(1)}
    assert psub(fenergy,average_product(pf,pf,B,True))==average_product(qf,qf,B,True)
    return pf,qf,dict(exact_projection_domination_identity=True,
        exact_signed_pairing_decomposition=True,cross_terms_exactly_zero=2,
        exact_residual_variance_identity=True)


def current(signal,A,w,B,H):
    out=defaultdict(F)
    for j in range(H):
        for r,ar in ((1,2),(2,-1)):
            d=r*j
            for t in range(1,B-d+1):
                if not w[t]: continue
                for phase,c in signal[t+d].items(): add(out,A[t+d]+phase,F(ar,B*H)*w[t]*c)
                for phase,c in signal[t].items(): add(out,A[t+d]+phase,-F(ar,B*H)*w[t]*c)
    return dict(out)


def exact_current_check(A,Z,labels,gamma,B):
    pf,qf,checks=formal_projection_checks(A,Z,labels,gamma,B)
    # Reuse the fixed window definition only; no source or current helper is imported.
    donor=Path(__file__).parents[2]/'triangle_action_current'/'arithmetic'/'probe.py'
    spec=importlib.util.spec_from_file_location('declared_window_only',donor)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    w={t:mod.window(F(t,B),2) for t in range(1,B+1)}
    H=2
    assert 2*(H-1)<F(1,8)*B
    actual={t:monomial(Z[t]) for t in Z}
    i=current(actual,A,w,B,H)
    io=current(pf,A,w,B,H)
    ir=current(qf,A,w,B,H)
    assert psub(i,io)==ir
    # Independently check WC-identity for the encoded field, which is not a unit phase.
    target,reference,error=defaultdict(F),defaultdict(F),defaultdict(F)
    for t in range(1,B+1):
        for phase,c in pf[t].items(): add(target,A[t]+phase,w[t]*c/B)
    for j in range(H):
        for r,ar in ((1,2),(2,-1)):
            d=r*j
            for t in range(1,B-d+1):
                for phase,c in pf[t].items(): add(reference,A[t+d]+phase,F(ar,B*H)*w[t]*c)
    for u in range(1,B+1):
        defect=sum((mod.window(F(u,B),2)-2*mod.window(F(u-j,B),2)
                    +mod.window(F(u-2*j,B),2) for j in range(H)),F(0))/H
        for phase,c in pf[u].items(): add(error,A[u]+phase,defect*c/B)
    assert not psub(psub(psub(target,reference),io),error)
    return dict(**checks,exact_current_linearity=True,
                exact_encoded_WC_identity=True,finite_H=H,
                optimized_asymptotic_schedule_tested=False)


def complex_phase(turn):
    x=2*pi*float(turn % 1)
    return complex(cos(x),sin(x))


def diagnostics(A,Z,labels,B):
    a={t:complex_phase(v) for t,v in A.items()}
    f={t:complex_phase(v) for t,v in Z.items()}
    da=df=0.; visible=0j
    for group in cells(labels):
        aa=sum(a[t] for t in group)/len(group)
        ff=sum(f[t] for t in group)/len(group)
        da+=len(group)*abs(aa)**2/B
        df+=len(group)*abs(ff)**2/B
        visible+=len(group)*aa*ff/B
    c=sum(a[t]*f[t] for t in a)/B
    return dict(primary_projection_float=da,complement_projection_float=df,
                complement_residual_float=1-df,selected_overlap_abs_float=abs(c),
                encoded_overlap_abs_float=abs(visible),
                residual_overlap_abs_float=abs(c-visible),
                note='floating diagnostics only; not asymptotic or interval certificates')


def controls():
    # Exact nondegenerate saturation of both the projection angle and its inversion.
    apoints=[(F(3,5),F(4,5)),(F(3,5),F(-4,5))]
    fpoints=[(F(12,13),F(-5,13)),(F(12,13),F(5,13))]
    assert all(x*x+y*y==1 for x,y in apoints+fpoints)
    amean=tuple(sum(x[j] for x in apoints)/2 for j in (0,1))
    fmean=tuple(sum(x[j] for x in fpoints)/2 for j in (0,1))
    a=sum(x*x for x in amean); r=1-sum(x*x for x in fmean)
    eta=sum(x*u-y*v for (x,y),(u,v) in zip(apoints,fpoints))/2
    assert sum(x*v+y*u for (x,y),(u,v) in zip(apoints,fpoints))==0
    visible=amean[0]*fmean[0]-amean[1]*fmean[1]
    residual=eta-visible
    assert visible+residual==eta
    assert visible**2==a*(1-r) and residual**2==(1-a)*r
    assert (eta*F(4,5)-F(3,5)*F(33,65))**2==r
    # Coherent lock with fourth roots; trivial observer vs exact counter.
    B=16
    phase={t:F(t,4) % 1 for t in range(1,B+1)}
    opposite={t:-phase[t] % 1 for t in phase}
    constant={t:0 for t in phase}; counter={t:t for t in phase}
    assert average_product({t:monomial(phase[t]) for t in phase},
        {t:monomial(opposite[t]) for t in phase},B)=={F(0):F(1)}
    full=projected(phase,counter)
    assert average_product(full,full,B,True)=={F(0):F(1)}
    # The trivial mean is (1+i-1-i)/4=0, evaluated in Q(i).
    mean=projected(phase,constant)[1]
    real=mean.get(F(0),0)-mean.get(F(1,2),0)
    imag=mean.get(F(1,4),0)-mean.get(F(3,4),0)
    assert real==imag==0
    # A countdown's eventual period is one, but all these clocks are transient.
    countdown={t:B-t for t in range(1,B+1)}
    assert len(set(countdown.values()))==B
    wrong_gamma={t:0 for t in countdown}
    mapping={}; conflicts=0
    for t in countdown:
        if wrong_gamma[t] in mapping and mapping[wrong_gamma[t]]!=countdown[t]: conflicts+=1
        mapping[wrong_gamma[t]]=countdown[t]
    assert conflicts>0
    # External mode changes every tick retain a full clock despite one internal state.
    modes={t:(t,0) for t in range(1,B+1)}
    assert len(set(modes.values()))==B
    return dict(sharp_unit_phase_example={'a':str(a),'r':str(r),'overlap':str(eta),
        'A_points':[[str(v) for v in x] for x in apoints],
        'F_points':[[str(v) for v in x] for x in fpoints],
        'visible_overlap':str(visible),'residual_overlap':str(residual)},
        coherent_lock_overlap='1',trivial_observer_projected_energy='0',
        counter_observer_projected_energy='1',counter_state_budget=B,
        omitted_transient_conflicts=conflicts,
        external_refresh_segments=B,external_internal_states=1,
        no_conditional_information_implication=True)


def main():
    rows=[]; source_rows=[]; exact_rows=[]
    for B in (32,64,127,257):
        A,Z,ports,source_row=chart(B)
        source_rows.append(source_row)
        for precision,size,mode in (((1,1),3,2),((2,1),4,1),((2,2),3,0)):
            for cut_count in (1,3):
                cuts=[1,B+1] if cut_count==1 else [1,B//3+1,2*B//3+1,B+1]
                obs,gamma,cycle_rows=realize(ports,precision,B,size,cuts,mode)
                D=size*period(precision)
                assert all(x['transient']+x['period']<=D for x in cycle_rows)
                assert len(set(gamma.values()))<=cut_count*D
                row=dict(B=B,precisions=precision,states=size,input_period=period(precision),
                         D=D,segments=cut_count,cycles=cycle_rows,
                         observed_cells=len(set(obs.values())),dominating_cells=len(set(gamma.values())),
                         classification_exact=True,diagnostic=diagnostics(A,Z,obs,B))
                rows.append(row)
                if B==32 and cut_count==1:
                    exact_rows.append(dict(B=B,precision=precision,states=size,
                        checks=exact_current_check(A,Z,obs,gamma,B)))
    payload=dict(status='PASS',source_charts=source_rows,observer_cases=rows,
        exact_projection_current_cases=exact_rows,controls=controls(),
        counts={'source_charts':len(source_rows),'observer_classifications':len(rows),
                'exact_projection_current_cases':len(exact_rows)},
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        limitations=['fixed finite charts, no normality inference',
                     'complex energy displays are floating diagnostics',
                     'asymptotic RV06 constants and onset are not numerically certified',
                     'only the declared terminal-depth observer interface is tested'])
    print(json.dumps(payload,indent=2,sort_keys=True))


if __name__=='__main__': main()
