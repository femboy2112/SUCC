"""AMBIENT VIBES: exact synthetic condition-inference diagnostics.

No real host instrumentation, network I/O, packet simulation, covert signaling,
transport encoding or cryptographic implementation. The freshness flag is a
contract for an already validated report, not an implementation of validation.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
import json
import hashlib
import math

STATES=('HEALTHY','DEGRADED','CRITICAL')
READINGS=('normal','warning','severe')
PHASES=(F(0),F(1,4),F(1,2))


def distance(x,y):
    d=(x-y)%1
    return 2*d*(1-d)

K=tuple(tuple(distance(x,y) for y in PHASES) for x in PHASES)


def green(p,q):
    d=tuple(a-b for a,b in zip(p,q))
    return -sum(d[i]*d[j]*K[i][j] for i,j in product(range(3),repeat=2))/2


def uncertainty(p):
    return sum(p[i]*p[j]*K[i][j] for i,j in product(range(3),repeat=2))/2


def risk(p):
    return sum(p[i]*K[i][0] for i in range(3))


def entropy(p):
    return -sum(float(x)*math.log(float(x)) for x in p if x)


def kl(p,q):
    if any(a and not b for a,b in zip(p,q)):
        return math.inf
    return sum(float(a)*math.log(float(a/b)) for a,b in zip(p,q) if a)


def logloss(truth,forecast):
    return entropy(truth)+kl(truth,forecast)


def brier(truth,forecast):
    return 1-2*sum(a*b for a,b in zip(truth,forecast))+sum(b*b for b in forecast)


def green_loss(truth,forecast):
    return uncertainty(truth)+green(truth,forecast)


def row(*p):
    out=tuple(F(x)/100 for x in p)
    assert all(x>=0 for x in out) and sum(out)==1
    return out


@dataclass(frozen=True)
class Model:
    initial:tuple
    T:tuple
    E:tuple

# Fixed diagnostic model, not fitted to actual telemetry or to test results.
NOMINAL=Model(row(85,12,3),(row(94,5,1),row(15,78,7),row(8,22,70)),
              (row(94,5,1),row(25,60,15),row(5,20,75)))
# Different held-out operating law; nominal forecasts are not recalibrated.
SHIFTED=Model(row(75,18,7),(row(88,9,3),row(10,78,12),row(5,15,80)),
              (row(86,11,3),row(35,48,17),row(16,27,57)))
# Hostile sensor failure control: system stays critical, sensor stuck normal.
STUCK=Model(row(0,0,100),(row(100,0,0),row(0,100,0),row(0,0,100)),
            (row(100,0,0),row(100,0,0),row(100,0,0)))


def predict(p,model):
    return tuple(sum(p[i]*model.T[i][j] for i in range(3)) for j in range(3))


def observe(p, reading, model):
    """Normalized likelihood update; None is an ignored/missing observation.

    Ignoring missingness requires the missingness mechanism itself to be
    noninformative about the latent state. Freshness is separately gated.
    """
    if reading is None:
        return p,F(1)
    if reading not in READINGS:
        raise ValueError('unsupported reading')
    k=READINGS.index(reading)
    weighted=tuple(p[i]*model.E[i][k] for i in range(3))
    z=sum(weighted)
    if not z:
        return None,F(0)
    return tuple(x/z for x in weighted),z


def trace(readings,model=NOMINAL):
    p=model.initial; mass=F(1); out=[]
    for t,x in enumerate(readings):
        if t: p=predict(p,model)
        p,z=observe(p,x,model)
        mass*=z
        if p is None:
            return None,F(0)
        out.append(p)
    return out,mass


def snapshot(n,last,model):
    p=model.initial
    for _ in range(n-1): p=predict(p,model)
    return observe(p,last,model)[0]


def age_status(p, age, attested=True, max_age=3):
    """Illustrative, non-deployment action policy on a validated evidence record."""
    if p is None or not attested or age is None or age<0 or age>max_age:
        return 'UNKNOWN'
    if p[2]>=F(3,5):return 'CRITICAL'
    if p[1]+p[2]>=F(3,5):return 'DEGRADED'
    if p[0]>=F(9,10):return 'HEALTHY'
    return 'UNCERTAIN'


def summary(p,age=0,attested=True):
    h=(F(1),F(0),F(0))
    r=risk(p); g=green(p,h); u=uncertainty(p)
    assert r==g+u
    return {'posterior_exact':[str(x) for x in p], 'posterior':[float(x) for x in p],
            'risk_exact':str(r),'normalized_risk':float(2*r),'coherent_green':float(g),
            'uncertainty_green':float(u),'entropy_nats':entropy(p),
            'age_observation_ticks':age,'trust_flag':attested,'verdict':age_status(p,age,attested)}


def cases():
    seqs={
        'normal':('normal',)*8,
        'deterioration':('normal',)*4+('warning',)*3+('severe',)*2,
        'transient_alarm':('normal',)*4+('severe',)+('normal',)*4,
        'silent_gap':('normal',)*5+(None,)*4,
        'stuck_normal_ground_truth_critical':('normal',)*8,
    }
    out={}
    for name,seq in seqs.items():
        path,_=trace(seq); age=None; rows=[]
        for t,(reading,p) in enumerate(zip(seq,path)):
            age=0 if reading is not None else (None if age is None else age+1)
            predicted=NOMINAL.initial if t==0 else predict(path[t-1],NOMINAL)
            update=green(p,predicted); update_i=kl(p,predicted)
            assert update_i+1e-11>=4*float(update)
            rows.append({'tick':t,'reading':reading,**summary(p,age),
                         'predicted_risk':float(2*risk(predicted)),
                         'update_green_exact':str(update),'update_green':float(update),
                         'update_kl_nats':update_i})
        out[name]=rows
    p=trace(seqs['normal'])[0][-1]
    out['invalid_attestation']=[{'tick':7,**summary(p,0,False)}]
    # Exact same readings in the normal and stuck controls: no sensor-only
    # inference can distinguish their true conditions without further contact.
    return out


def rational_receipt(x):
    """Exact deterministic receipt; large fractions are hash-committed.

    Canonical encoding: sign byte, u64 big-endian numerator byte length,
    minimal unsigned numerator bytes, then minimal unsigned denominator
    bytes. The full value remains regenerable by the exact computation.
    """
    x=F(x)
    if max(x.numerator.bit_length(),x.denominator.bit_length())<=768:
        return str(x)
    a=abs(x.numerator); b=x.denominator
    n=a.to_bytes((a.bit_length()+7)//8 or 1,'big')
    d=b.to_bytes((b.bit_length()+7)//8 or 1,'big')
    encoded=bytes([int(x<0)])+len(n).to_bytes(8,'big')+n+d
    return {'numerator_bits':a.bit_length(),'denominator_bits':b.bit_length(),'sha256':hashlib.sha256(encoded).hexdigest()}


def exhaustive(n,truth_model,forecast_model=NOMINAL):
    """Enumerate every reading history for a declared same-time target S_(n-1)."""
    metrics={a:{b:F(0) if b!='log_nats' else 0. for b in ('brier','green','log_nats')} for a in ('history','snapshot')}
    mass_total=F(0); J=F(0); info=0.; exact_brier_gain=F(0); exact_tv_bound=F(0)
    for x in product(READINGS,repeat=n):
        true,mass=trace(x,truth_model)
        if not mass:continue
        mass_total+=mass; p=true[-1]; q=snapshot(n,x[-1],truth_model)
        a=trace(x,forecast_model)[0][-1]; b=snapshot(n,x[-1],forecast_model)
        j=green(p,q); J+=mass*j; info+=float(mass)*kl(p,q)
        exact_brier_gain+=mass*sum((i-k)**2 for i,k in zip(p,q))
        v=sum(abs(i-k) for i,k in zip(p,q))/2
        assert 0<=j<=v*v/2
        exact_tv_bound+=mass*v*v/2
        for name,forecast in (('history',a),('snapshot',b)):
            metrics[name]['brier']+=mass*brier(p,forecast)
            metrics[name]['green']+=mass*green_loss(p,forecast)
            metrics[name]['log_nats']+=float(mass)*logloss(p,forecast)
    assert mass_total==1 and info+1e-11>=4*float(J)
    if truth_model==forecast_model:
        assert metrics['snapshot']['green']-metrics['history']['green']==J
        assert metrics['snapshot']['brier']-metrics['history']['brier']==exact_brier_gain
        assert abs(metrics['snapshot']['log_nats']-metrics['history']['log_nats']-info)<1e-11
    return {'n':n,'possible_histories':3**n,'mass_exact':str(mass_total),
            'true_posterior_information_gain_nats':info,'true_posterior_green_gain':float(J),
            'true_posterior_green_gain_exact':rational_receipt(J),'true_posterior_half_tv_squared_exact':rational_receipt(exact_tv_bound),
            'forecast_metrics':{a:{b:float(z) for b,z in v.items()} for a,v in metrics.items()},
            'forecast_exact_scores':{a:{b:rational_receipt(z) for b,z in v.items() if b!='log_nats'} for a,v in metrics.items()}}


def brute_joint(readings,model=NOMINAL):
    """Independent short-history direct sum over every latent trajectory."""
    counts=[F(0)]*3
    for seq in product(range(3),repeat=len(readings)):
        p=model.initial[seq[0]]
        for t,(s,x) in enumerate(zip(seq,readings)):
            if t:p*=model.T[seq[t-1]][s]
            if x is not None:p*=model.E[s][READINGS.index(x)]
        counts[seq[-1]]+=p
    mass=sum(counts)
    return tuple(p/mass for p in counts),mass


def receipt():
    return {'scope':'synthetic condition inference; approved explicit report assumed, no real instrumentation or communication mechanism',
            'state_phases':[str(x) for x in PHASES], 'distance_matrix':[[str(y) for y in x] for x in K],
            'nominal':exhaustive(6,NOMINAL), 'shifted_holdout':exhaustive(6,SHIFTED),
            'stuck_sensor_control':exhaustive(6,STUCK), 'timelines':cases()}

if __name__=='__main__':
    print(json.dumps(receipt(),indent=2,sort_keys=True))
