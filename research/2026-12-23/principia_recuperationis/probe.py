"""Chronological recovery on fixed synthetic sensor observations.

No network I/O, packet histories, waveform/communication designs, phase
acquisition, covert throughput or transport analysis. Event opportunities
are synthetic inspections. Binary readings distinguish physical regimes
only under the explicitly declared sensor law.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, log, log2
import hashlib
import json

HALF=F(1,2)
# Fixed diagnostic sensor law: P(warning | healthy/degraded condition).
SENSOR=(F(1,5),F(7,10))
PRIOR=HALF


def H(p):
    return -sum(float(a)*log(float(a)) for a in (p,1-p) if a)


def pair_metrics(a,b):
    """Unnormalized joint mass by target state at a report cell."""
    m=a+b
    if not m:return (F(0),F(0),0.)
    p=b/m
    # Antipodal circle target chart, as in RELATIONIS controls.
    return min(a,b),m*p*(1-p)/2,float(m)*H(p)


def aggregate(cells):
    items=[pair_metrics(a,b) for a,b in cells]
    return tuple(sum(v[i] for v in items) for i in range(3))


@lru_cache(None)
def event_risk(n, sensor=SENSOR, prior=PRIOR):
    """Expected Bayes error, Green dispersion, Shannon conditional entropy.

    Each received sensor record is an independent direct observation of the
    same frozen latent condition given that condition. No serial message or
    transmission mechanism is modeled.
    """
    if n<0:raise ValueError('negative observation count')
    cells=[]
    for k in range(n+1):
        a=(1-prior)*comb(n,k)*sensor[0]**k*(1-sensor[0])**(n-k)
        b=prior*comb(n,k)*sensor[1]**k*(1-sensor[1])**(n-k)
        cells.append((a,b))
    assert sum(a+b for a,b in cells)==1
    return aggregate(cells)


def binomial(n,q):
    return tuple(F(comb(n,k))*q**k*(1-q)**(n-k) for k in range(n+1))


def mix_counts(weights,sensor=SENSOR,prior=PRIOR):
    assert sum(weights)==1 and all(w>=0 for w in weights)
    values=[event_risk(n,sensor,prior) for n in range(len(weights))]
    return tuple(sum(w*v[i] if i<2 else float(w)*v[i] for w,v in zip(weights,values)) for i in range(3))


def clock_risk(t,inspection,retention,sensor=SENSOR,prior=PRIOR):
    """Synthetic clock: independent inspection opportunities per tick;
    independent archive retention. No reference to a network or link rate.
    Gaps geometric when opportunity probability is constant and nonzero.
    """
    if t<0 or not (0<=inspection<=1 and 0<=retention<=1):raise ValueError('clock domain')
    return mix_counts(binomial(t,inspection*retention),sensor,prior)


def direct_erasure(n,retention,sensor=SENSOR,prior=PRIOR):
    """Independent exhaustive sum over actual indexed mark tuples, with missing marks."""
    cells=[]
    for xs in product((None,0,1),repeat=n):
        weights=[]
        for theta,p in zip(sensor,(1-prior,prior)):
            w=p
            for x in xs:
                w*=1-retention if x is None else retention*(theta if x==1 else 1-theta)
            weights.append(w)
        cells.append(tuple(weights))
    assert sum(a+b for a,b in cells)==1
    return aggregate(cells)


def bound(t,inspection,retention,m):
    """Risk bound from insufficient diagnostic-record probability; all time units synthetic."""
    w=binomial(t,inspection*retention)
    tail=sum(w[:m])
    if m<1:raise ValueError('positive record-count threshold')
    r0=event_risk(0)[0];rm=event_risk(m)[0]
    ceiling=rm+(r0-rm)*tail
    actual=mix_counts(w)[0]
    assert actual<=ceiling
    return actual,ceiling,tail


def duration_case(long_probs):
    """Same mark observation, duration ancillary or condition-dependent.

    Short/long are abstract recorded machine-cycle categories, not a
    constructed communications timing channel.
    """
    mark_cells=[];full=[]
    for x in (0,1):
        a=(1-PRIOR)*(SENSOR[0] if x else 1-SENSOR[0]); b=PRIOR*(SENSOR[1] if x else 1-SENSOR[1])
        mark_cells.append((a,b))
        for d in (0,1):
            aa=a*(long_probs[0] if d else 1-long_probs[0]);bb=b*(long_probs[1] if d else 1-long_probs[1])
            full.append((aa,bb))
    assert sum(a+b for a,b in full)==1
    order=aggregate(mark_cells);both=aggregate(full)
    delta=order[2]-both[2];g=order[1]-both[1]
    assert g>=0 and delta+1e-12>=4*float(g)
    return {'mark_only':record(order),'mark_and_duration':record(both),'duration_information_nats':delta,
            'duration_green_gain_exact':str(g),'duration_green_gain':float(g)}


def freshness(flip,k):
    """Symmetric Markov condition transition, last event state known.
    Elapsed transition count k is assumed known; no fresh state measurements.
    """
    if not 0<=flip<=HALF or k<0:raise ValueError('domain')
    return (1-(1-2*flip)**k)/2


def direct_transition(flip,k):
    p=F(0)
    for _ in range(k):p=(1-p)*flip+p*(1-flip)
    return p


def one_shot(retention):
    """One diagnostic event uniquely reports a condition; later unrelated
    observations are independent of it. Loss of the one event persists.
    """
    if not 0<=retention<=1:raise ValueError('domain')
    return (1-retention)/2,(1-retention)/8,float(1-retention)*log(2)


def poset_control(x=2):
    """Two noncommuting state transitions on one mark. Incomparable order
    is not licensed by a partially recorded chronology.
    """
    a=lambda z:z+1
    b=lambda z:2*z
    return {'A_then_B':b(a(x)),'B_then_A':a(b(x))}


def rational_receipt(x):
    x=F(x)
    if max(x.numerator.bit_length(),x.denominator.bit_length())<=768:return str(x)
    a=abs(x.numerator);b=x.denominator
    n=a.to_bytes((a.bit_length()+7)//8 or 1,'big');d=b.to_bytes((b.bit_length()+7)//8 or 1,'big')
    return {'numerator_bits':a.bit_length(),'denominator_bits':b.bit_length(),
            'sha256':hashlib.sha256(bytes([int(x<0)])+len(n).to_bytes(8,'big')+n+d).hexdigest()}


def record(v):
    return {'bayes_error_exact':rational_receipt(v[0]),'bayes_error':float(v[0]),
            'green_dispersion_exact':rational_receipt(v[1]),'green_dispersion':float(v[1]),'entropy_nats':v[2]}


def receipt():
    nvals=(0,1,2,4,8,12,16,24)
    risk=[{'records':n,**record(event_risk(n))} for n in nvals]
    # Both clocks are synthetic, declared before computation; independent of
    # latent condition. They do not measure or forecast communication rates.
    clock=[]
    for t in (0,4,8,12,16,24):
        clock.append({'ticks':t,'full_archive':record(clock_risk(t,HALF,F(1))),
                      'transient_missing':record(clock_risk(t,HALF,HALF))})
    bounds=[]
    for t in (8,16,24):
        a,b,c=bound(t,HALF,HALF,4)
        bounds.append({'ticks':t,'actual_error':float(a),'upper_bound':float(b),'fewer_than_four_records':float(c)})
    return {'scope':'fixed-condition synthetic sensor inference; no communications or network mechanism',
            'mark_sensor_warning_probabilities':[str(x) for x in SENSOR],
            'record_count_tower':risk,'inspection_clocks':clock,'risk_bounds':bounds,
            'duration_ancillary':duration_case((F(1,3),F(1,3))),
            'duration_informative':duration_case((F(1,4),F(3,4))),
            'one_shot_loss':record(one_shot(HALF)),
            'indistinguishable_sensor':record(event_risk(16,(F(2,5),F(2,5)))),
            'freshness':[{'event_gap':k,'error':float(freshness(F(1,10),k)),'error_exact':str(freshness(F(1,10),k))} for k in (0,1,2,4,8,16)],
            'poset_control':poset_control()}

if __name__=='__main__':print(json.dumps(receipt(),indent=2,sort_keys=True))
