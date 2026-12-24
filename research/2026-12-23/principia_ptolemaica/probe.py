"""Transverse discrepancy on declared laws; native BBP mixed characters.

All native phases enclosed from actual modular four-lane BBP terms using
the inherited certified instrument; no digit oracle or independent-source claim.
"""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import sys
import json

ROOT=Path(__file__).resolve().parents[2]/'2026-12-22'

def load(name,path):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m

U=load('ptol_shadow',ROOT/'principia_umbrae/probe.py')
# The inherited certified instrument imports its sibling as "probe".
# Restore the existing module even if import fails; no donor files modified.
previous=sys.modules.get('probe')
try:
    sys.modules['probe']=U
    C=load('ptol_boxes',ROOT/'principia_umbrae/cohort_probe.py')
finally:
    if previous is None: sys.modules.pop('probe',None)
    else: sys.modules['probe']=previous


def signed_law(mu,nu):
    if any(v<0 for p in (mu,nu) for v in p.values()) or any(sum(p.values())!=1 for p in (mu,nu)):
        raise ValueError('two probability laws required')
    rows={}
    for r in sorted(mu.keys()|nu.keys()):
        a,b=mu.get(r,Q()),nu.get(r,Q())
        if a+b: rows[r]=((a+b)/2,2*(a-b)/(a+b))
    return rows


def project(rows,report):
    w=defaultdict(Q); s=defaultdict(Q)
    for r,(p,d) in rows.items():
        k=report(r);w[k]+=p;s[k]+=p*d
    return {r:s[report(r)]/w[report(r)] for r in rows}


def norm(rows,f):
    return sum((p*f[r]**2 for r,(p,d) in rows.items()),Q())


def transverse(mu,nu,a,b):
    rows=signed_law(mu,nu)
    q=project(rows,a);r=project(rows,b);j=project(rows,lambda x:(a(x),b(x)))
    D={x:d for x,(p,d) in rows.items()}
    gain=norm(rows,{x:j[x]-q[x] for x in rows})
    residual=norm(rows,{x:D[x]-j[x] for x in rows})
    initial=norm(rows,{x:D[x]-q[x] for x in rows})
    assert gain==norm(rows,j)-norm(rows,q) and initial==gain+residual
    return dict(coarse=str(norm(rows,q)),other=str(norm(rows,r)),joint=str(norm(rows,j)),
                full=str(norm(rows,D)),transverse=str(gain),unresolved=str(residual),
                raw=[[list(x),str(p),str(d)] for x,(p,d) in rows.items()])


def graph(L,sign):
    if L<3 or L%2==0 or sign not in (-1,1):raise ValueError('odd L>=3, signed graph required')
    return {(j,sign*j%L):Q(1,L) for j in range(L)}


def marginal(mu,i):
    out=defaultdict(Q)
    for r,v in mu.items():out[r[i]]+=v
    return dict(out)


def hist_sum(mu,L):
    out=defaultdict(Q)
    for (a,b),v in mu.items():out[(a+b)%L]+=v
    return dict(sorted(out.items()))


def graph_pair(L):
    a,b=graph(L,-1),graph(L,1)
    assert marginal(a,0)==marginal(b,0) and marginal(a,1)==marginal(b,1)
    t=transverse(a,b,lambda r:r[0],lambda r:r[1])
    assert Q(t['transverse'])==4*Q(L-1,L)
    assert t['coarse']==t['other']=='0' and t['unresolved']=='0'
    return {'L':L,**t,'cancel_sum':{str(x):str(v) for x,v in hist_sum(a,L).items()},
            'reinforce_sum':{str(x):str(v) for x,v in hist_sum(b,L).items()}}


def hidden_mark():
    # Two models disagree on a third mark, identical even under the joint
    # available first two marks. The introduced reference carrier is explicit.
    a={(i,j,0):Q(1,4) for i in range(2) for j in range(2)}
    b={(i,j,1):Q(1,4) for i in range(2) for j in range(2)}
    return transverse(a,b,lambda r:r[0],lambda r:r[1])


def cohort(q,bank,offset):
    M=U.cohort_bank(bank)
    first=(q+7)//8+M+offset*M
    g,L,values=U.vacuum_labels(q,M,first)
    assert sorted(values)==list(range(values[0]%g,q,g))
    omega=Q(values[0]%g,q)
    old=Q()
    for p,s in bank:
        T=U.order16(p)*p**(2*s)
        old+=U.periodic_shadow(lambda j,p=p,s=s:U.shell_force(j,p,s),T)
    O=Q(pow(16,first,old.denominator))*old%1
    assert pow(16,M,old.denominator)==1%old.denominator
    rows=[];phases=[]
    for i,w in enumerate(values):
        n=first+i*M
        lo,err=C.floor_phase(n)
        b=Q(lo,C.SCALE); j=(w-values[0]%g)//g
        W=Q(j,L)
        R=(b-O-omega-W)%1
        assert (W+R+O+omega-b)%1==0
        rows.append([n,w,j,lo,str(err)])
        phases.append((W,R,err))
    boxes={}
    # W uniform; product of actual W and R marginals has zero coefficient
    # for h nonzero modulo L. The mixed diagonal directly tests departure.
    for h in (1,2,3):
        if h%L==0:continue
        z=[((W+R)%1,err) for W,R,err in phases]
        box=C.char_box(z,h)
        assert box==C.char_box([((Q(row[3],C.SCALE)-O-omega)%1,Q(row[4])) for row in rows],h)
        lo,hi=box['modulus_squared'];scale=box['modulus_squared_scale']
        boxes[str(h)]={'native_diagonal':box,'matched_product_exact_zero':True,
             'separates_product':lo>0,'separates_unit_graph':hi<scale}
    return {'q':q,'bank':[list(x) for x in bank],'M':M,'L':L,'g':g,'offset':offset,
            'first':first,'last':first+(L-1)*M,'old_phase':str(O),'omega':str(omega),
            'rows_n_w_j_floor_error':rows,'mixed_diagonal':boxes}


def moment_rival(n,k,lower,close=False):
    H=load('ptol_horizon',ROOT/'principia_horizontis/probe.py')
    if close:
        a,target,bound,_,_=H.close_rival(n,k,lower)
    else:
        target=Q(1,8);a=H.rival(n,k,target,lower=lower);bound=None
    D=[4,-4,0,2,-1]
    num=H.add(H.mul(D,a),[-1,1])
    assert num != [0]
    # Remove certified endpoint multiplicities; remaining degree bounds
    # all interior sign changes. No approximate root isolation required.
    w=H.weight(k,lower)
    rem=H.quotient(num,w)
    limit=len(rem)
    actual=[H.front.force(j) for j in range(1,n+1)]
    assert [H.pulse(a,j) for j in range(1,n+1)]==actual
    assert target==H.moment(a) and target.denominator&(target.denominator-1)==0
    first=None
    for j in range(n+1,limit+1):
        d=H.pulse(a,j)-H.front.force(j)
        if d: first=(j,d);break
    assert first is not None
    return {'prefix':n,'upper_jet':k,'lower_jet':lower,'degree':len(a)-1,
            'interior_degree_bound':limit-1,'discovery_by':limit,
            'first_different_pulse':first[0],'signed_difference':str(first[1]),
            'dyadic_target':str(target),'certified_close_bound':str(bound) if close else None,
            'polynomial_coefficients':[str(v) for v in a]}


def run():
    C.calibrate()
    # Fixed choices before evaluating characters: repeat nonoverlapping
    # cohorts and a different old-form bank, all from the same source.
    cases=[(81,[(3,1)],0),(81,[(3,1)],3),
           (729,[(3,1)],0),(729,[(3,1)],27),
           (81,[(3,1),(5,1)],0)]
    return {'scope':'finite declared rivals and exact native-source interval probes',
        'graph_controls':[graph_pair(L) for L in (3,9,27)],
        'hidden_mark':hidden_mark(),
        'moment_rivals':[moment_rival(3,2,1),moment_rival(6,4,3),moment_rival(2,2,2,True)],
        'native_cohorts':[cohort(*x) for x in cases],
        'native_scale':C.SCALE,
        'method':'authentic modular BBP floors + inherited native tail + rational Taylor intervals'}

if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
