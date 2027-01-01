"""Exact local refinement, R_N separation, anchor lifetimes and native receipts."""
from spectral_exhaustion import *
import json

def fmt(a):return [str(v) for v in a]
def reject(f):
    try:f()
    except ValueError:return True
    raise AssertionError("invalid input accepted")

def run_probe(max_depth=12):
    layer=[origin()]
    layers=[];rows=[];birthmarks={13:0};deathmarks={};reasons={}
    anchor_caps=[];birth_caps=[];death_caps=[];cap=127
    checked_children=0;checked_deaths=0;finite_cells=0
    sample=None;carry_death=None;all_carry_deaths=[];carry_death_receipts=[]
    lineage={():[]}
    for n in range(max_depth+1):
        native_rows=list(survivor_cells(n))
        native={w:Cell.from_native(w,I) for w,I in native_rows}
        assert {c.w:c for c in layer}==native
        assert len({c.first for c in layer})==len(layer)
        # Independent literal seed-census membership and proof scope.
        xs=set()
        for c in layer:
            upper=(4095-c.first)//c.stride+1
            if c.count is not None:upper=min(upper,c.count)
            for k in range(max(0,upper)):
                x=c.source(k);assert x not in xs and safe_extremal(x,n)
                xs.add(x)
        assert xs==points_through(native_rows,4095)
        finite_cells+=sum(c.count is not None for c in layer)
        # Exact upward bound even if finite cells are replaced by infinite
        # ones. Exact rational lift quadrature, separate from anchor weights.
        delta=density(layer);lo,hi=lift_bounds(layer)
        rem=remainder_bound(layer);unif=uniform_remainder(n)
        assert delta<=density_cap(n) and lo<=rem<=unif
        if n:
            for p in (2,3,5):
                assert length_proxy(layer,p)*(2**p-1)<=length_proxy(layers[-1],p)
        # Outward rounding may add at most one dyadic ulp per cell.
        assert hi<=rem+Q(len(layer),2**80)
        alo,ahi=weight_bounds(c.first for c in layer)
        mlo,mhi=survivor_mass(native_rows,terms=8,bits=80)
        assert alo+lo<=mhi and mlo<=ahi+hi
        if n<=4:
            # Rational PGF exact, arbitrary compact real point, with direct
            # geometric remainders and local transfer loss.
            for z in (Q(1,2),Q(4,5)):
                Z=sum((local_pgf(c,z) for c in layer),Q())
                A=sum((z**(2*c.first-1) for c in layer),Q())
                assert 0<=Z-A<=z**(2**(n+2))*Z
                for c in layer:
                    nxt=list(children(c));total=sum((local_pgf(s.child,z) for s in nxt),Q())
                    assert 0<=total<=local_pgf(c,z)
                    assert 0<=tail_fraction(c,z)<=z**(2*c.stride)
                    l,h=local_pgf_bounds(c,z,31)
                    assert l<=local_pgf(c,z)<=h
        anchors={c.first for c in layer}
        assert anchors==set(birthmarks)-set(deathmarks)
        layers.append(layer)
        anchor_caps.append(sum((Q(1,(x*2-1)**2) for x in anchors if x<=cap),Q()))
        rows.append(dict(depth=n,cells=len(layer),minimum=min(anchors),
                         finite_cells=sum(c.count is not None for c in layer),
                         density=str(delta),anchor_moment=fmt((alo,ahi)),
                         lift_moment=fmt((lo,hi)),lift_upper=str(rem),
                         uniform_upper=str(unif),census_count=len(xs)))
        if n==max_depth:break
        nxt,born,dead,kept=step(layer)
        checked_children+=len(nxt)
        birth_set={s.child.first for s in born};death_set={p.first for p in dead}
        assert not birth_set&set(birthmarks)
        assert all(p.first in birthmarks and p.first not in deathmarks for p in dead)
        for s in born:
            # Parent displacement >= 2^(n+1) and every birth is distinct.
            assert s.displacement>=2**(n+1) and s.child.first>=13+2**(n+1)
            birthmarks[s.child.first]=n+1
        for p in dead:
            d=death_receipt(p);checked_deaths+=1
            deathmarks[p.first]=n+1;reasons[d["reason"]]=reasons.get(d["reason"],0)+1
            if d["reason"]=="strict carry innovation":
                if carry_death is None:carry_death=d
                all_carry_deaths.append((p.first,n+1,d["displacement"]))
                carry_death_receipts.append(d)
        # Exact finite-cap polynomial/coefficient conservation and Gamma.
        birth_caps.append(sum((Q(1,(2*x-1)**2) for x in birth_set if x<=cap),Q()))
        death_caps.append(sum((Q(1,(2*x-1)**2) for x in death_set if x<=cap),Q()))
        blo,bhi=weight_bounds(birth_set);dlo,dhi=weight_bounds(death_set)
        assert bhi<=hi+Q(len(born),2**80) # births belong to parent lifts
        rows[-1].update(born_next=len(born),dead_next=len(dead),kept_next=len(kept),
                        born_moment=fmt((blo,bhi)),dead_moment=fmt((dlo,dhi)))
        # Track marked lineages without flattening the raw affine record.
        if n<6:
            arcs=[s for p in layer for s in children(p)]
            lineage={s.child.w:lineage[s.parent.w]+[s] for s in arcs}
            sample=deck_gamma(max(lineage.values(),key=lambda chain:chain[-1].child.first))
        layer=nxt
    raw=[anchor_caps[0]]+[b-d for b,d in zip(birth_caps,death_caps)]
    assert gamma(raw,1,1)==tuple(anchor_caps)
    assert gamma(anchor_caps,-1,1)==tuple(raw)
    births_dressed=gamma([Q()]+birth_caps,1,1)
    deaths_dressed=gamma([Q()]+death_caps,1,1)
    assert gamma(births_dressed,-1,1)==(Q(),)+tuple(birth_caps)
    assert gamma(deaths_dressed,-1,1)==(Q(),)+tuple(death_caps)
    assert tuple(anchor_caps)==tuple(anchor_caps[0]+b-d for b,d in zip(births_dressed,deaths_dressed))
    # All sources <=cap are exposed by the declared logarithmic depth,
    # and thereafter cannot be reborn.
    exposure_depth=next(n for n in range(20) if 13+2**(n+1)>cap)
    assert all(t<=exposure_depth for x,t in birthmarks.items() if x<=cap)
    assert all(anchor_caps[i+1]<=anchor_caps[i] for i in range(exposure_depth,len(anchor_caps)-1))
    controls=[]
    for n in (4,6,12,20,40,64):
        arc=all_one_control(n)
        assert arc.parent.first==2**(n+1)-1 and arc.child.first==arc.parent.first
        controls.append(dict(depth=n,parent=arc.parent.record(),child=arc.child.record(),
                             relative_loss_exponent=2*arc.parent.stride))
    # Finite clipped domains: a declared source cap, not a claim that the
    # uncapped native cells encountered so far have finite cardinality.
    clipped_checks=0
    for bound in (31,73,127,255):
        L=[Cell((),13,13,1,1,0,0,0,(bound-13)//2+1)]
        for i in range(7):
            expected={w:Cell.from_native(w,J) for w,I in survivor_cells(i)
                      if (J:=safe_interval(w,13,bound)) is not None}
            assert {c.w:c for c in L}==expected
            for c in L:
                assert c.count is not None
                clipped_checks+=1
            L=[a.child for c in L for a in children(c)]
    # Paid Talisman on actual parent deck including zero and alias at raw depth.
    paid=paid_deck(Cell.from_native((1,1),safe_interval((1,1))),[0,1,2],1)
    assert reject(lambda:paid_deck(Cell.from_native((1,1),safe_interval((1,1))),[3],1))
    # Exact finite-horizon coefficient identity for anchor chronology and
    # one source with a known finite lifetime in the capped tape.
    for x in (13,15,27):
        if x in birthmarks:
            b=birthmarks[x];d=deathmarks.get(x,max_depth+1)
            for i,L in enumerate(layers):
                assert (x in {p.first for p in L})==(b<=i<d)
    # Block hazard lower bound computed only from actual anchor deaths.
    block=[]
    if max_depth>=4:
        terminal={c.first for c in layers[-1]}
        for n in (0,1,3,max_depth//2,max_depth-1):
            killed={c.first for c in layers[n]}-terminal
            dlo,dhi=weight_bounds(killed)
            alo,ahi=weight_bounds(c.first for c in layers[n])
            eta=dlo/ahi
            assert 0<=eta<=1
            # Upper bound from only the surviving anchors at the earlier cut
            # plus the entire analytic non-anchor remainder at that cut.
            _,s=weight_bounds(c.first for c in layers[n] if c.first in terminal)
            assert Q(rows[-1]["anchor_moment"][0])+Q(rows[-1]["lift_moment"][0])<=s+remainder_bound(layers[n])
            block.append(dict(start=n,end=max_depth,eta_lower=str(eta),
                              upper=str(s+remainder_bound(layers[n]))))
    return dict(status="PASS: exact anchored spectral refinement",
                max_depth=max_depth,rows=rows,checked_children=checked_children,
                checked_deaths=checked_deaths,finite_cells=finite_cells,clipped_checks=clipped_checks,
                cumulative_births=len(birthmarks),cumulative_deaths=len(deathmarks),
                death_reasons=reasons,carry_death=carry_death,
                all_carry_deaths=all_carry_deaths,carry_death_receipts=carry_death_receipts,all_one_controls=controls,
                paid=paid,marked_gamma=sample,cap=cap,exposure_depth=exposure_depth,
                capped_anchor_moment=list(map(str,anchor_caps)),
                capped_gamma_impulses=list(map(str,raw)),
                capped_birth_moment=list(map(str,birth_caps)),
                capped_death_moment=list(map(str,death_caps)),
                capped_birth_gamma=list(map(str,births_dressed)),
                capped_death_gamma=list(map(str,deaths_dressed)),block_certificates=block)

if __name__=="__main__":
    print(json.dumps(run_probe(),sort_keys=True,indent=2))
