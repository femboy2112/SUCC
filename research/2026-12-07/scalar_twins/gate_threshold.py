"""Exact checks of finite dyadic memory, off events and their concentration."""
from fractions import Fraction as Q
from itertools import product
from math import ceil
import json


def numerator(k):
    return 960*k*k+1208*k+376


def pulse(k,j):
    return Q(numerator(k),16**(k+10*j))


def off_moments(j, spacing, length):
    start=16**j+10*j
    times=range(start,start+length)
    gates=list(range(start-10*j+1,start+length))
    gates=[k for k in gates if k%spacing==0]
    windows=[frozenset(k for k in gates if n-10*j<k<=n) for n in times]
    means=[Q(1,2**len(w)) for w in windows]
    expected=sum(means)/length
    assert min(means)>=Q(1,2**ceil(Q(10*j,spacing)))
    variance=sum(Q(1,2**len(a|b))-means[i]*means[l]
                 for i,a in enumerate(windows) for l,b in enumerate(windows))/length**2
    total=total_sq=Q(0)
    for bits in product((0,1),repeat=len(gates)):
        active={k for k,b in zip(gates,bits) if b}
        value=Q(sum(not active.intersection(w) for w in windows),length)
        total+=value
        total_sq+=value**2
    count=2**len(gates)
    assert total/count==expected and total_sq/count-expected**2==variance
    assert variance<=Q(20*j+1,4*length)
    return dict(j=j,spacing=spacing,times=length,masks=count,mean_off=str(expected),
                variance=str(variance))


def finite_orbit():
    # Include a shell crossing and past/future gates in the same integral.
    gates=[(k,j) for j in range(1,3)
           for k in range(16**j,min(16**(j+1),320))
           if k%(4+3*j)==0 and k%5!=1]
    correction=-sum(pulse(k,j) for k,j in gates)
    checks=0
    for n in range(240,303):
        direct=(16**n*correction)%1
        live=-sum(16**n*pulse(k,j) for k,j in gates if k<=n<k+10*j)
        tail=-sum(16**n*pulse(k,j) for k,j in gates if k>n)
        assert direct==(live+tail)%1
        assert abs(tail)<=Q(2544*16**10,15*(n+1)**8)
        checks+=1
    k=21
    assert numerator(k)%3!=0
    genuine=pulse(k,1)
    for n in range(k+10,k+50):
        assert (16**n*genuine)%1==0
        assert (16**n*genuine/3)%1!=0
    return dict(exact_phase_checks=checks,non_dyadic_mutation_hits=40)


def lacunarity():
    total=0
    for chosen in [(0,1,2,3,4),(1,4,7),(2,3,8,11),(0,6,12)]:
        choices=list(product((-1,0,1),repeat=len(chosen)))
        zeros=[v for v in choices if sum(a*16**s for a,s in zip(v,chosen))==0]
        assert zeros==[(0,)*len(chosen)]
        total+=len(choices)
    return total


def telescoping_control():
    gates=[13,48,97,145]
    cutoffs=[32,70,130,192,240]
    def tap(k):
        return sum(Q(a,8*k+j) for j,a in [(1,4),(4,-2),(5,-1),(6,-1)])
    values=[tap(k) for k in range(cutoffs[-1]+1)]
    assert all(a>b>0 for a,b in zip(values,values[1:]))
    target=sum(v/16**k for k,v in enumerate(values[:cutoffs[0]+1]))
    changes=[]
    for i,g in enumerate(gates):
        tail=range(cutoffs[i]+1,cutoffs[i+1]+1)
        correction=sum(values[k]/16**(k-g) for k in tail)
        assert 0<correction/values[g]<Q(16,15*16**(cutoffs[i]+1-g))<1
        changes.append(correction/16**g)
        partial=sum(values[k]/16**k for k in range(cutoffs[i+1]+1))
        assert partial-sum(changes)==target
        assert partial-sum(changes)+values[tail[-1]]/16**tail[-1]!=target
    return dict(gates=gates,cutoffs=cutoffs,exact_partial_checks=len(changes),
                omitted_last_tap_mutations=len(changes))


if __name__=="__main__":
    print(json.dumps(dict(windows=[off_moments(1,7,35),off_moments(2,9,42),off_moments(3,24,67)],
                          pulse_scope=finite_orbit(),tested_signed_frequencies=lacunarity(),
                          rational_row_control=telescoping_control()),indent=2))
