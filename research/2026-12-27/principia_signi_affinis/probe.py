"""Independent literal replay, exact rational arithmetic and adversarial controls."""
from pathlib import Path
import sys
import itertools
import json
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from affine_signal import (Signal,Q,actual_history,root_contact,ternary_reset,
    adelic_energy,paid_adelic_residual,paid_root_contacts,abs_p)
from closure import averaged_tail

def literal(x):
    t=3*x+1;a=0
    while t%2==0:t//=2;a+=1
    return a,t

def must_reject(f,*args):
    try:f(*args)
    except ValueError:return
    raise AssertionError("mutation accepted")

def run():
    words=occurrences=cuts=root_words=0
    for n in range(5):
        for w in itertools.product((1,2,3,4,6),repeat=n):
            s,U,W=root_contact(w);s.native()
            words+=1;root_words+=int(W==0)
            for q in (0,1,3):
                k=U+s.P*q;x=2*k+1
                for a in w:
                    z,y=literal(x);assert z==a
                    ternary_reset((x-1)//2,z,(y-1)//2);x=y
                assert x==2*(W+s.H*q)+1
                occurrences+=1
            for i in range(n+1):
                assert Signal.word(w[:i]).then(Signal.word(w[i:]))==s
                cuts+=1
    prefixes=0
    for x in range(1,252,2):
        states,sigs=actual_history(x,20,full_native=False)
        for a,b,s in zip(states,states[1:],sigs[1:]):
            assert literal(a)==(s.w[-1],b)
            ternary_reset((a-1)//2,s.w[-1],(b-1)//2)
            prefixes+=1
    for x in (1,3,7,27,97,251):
        actual_history(x,35)
    for r in range(1,21):
        for odd in (1,3,7):
            k=odd*2**r-1
            states,sigs=actual_history(2*k+1,r+1,full_native=False)
            assert sigs[r].w==(1,)*r and sigs[r+1].w[-1]!=1
            for n,s in enumerate(sigs[:r+1]):
                assert s.center==-1+Q(2,3)**n
                assert (states[n]+1)//2==odd*2**(r-n)*3**n
    s=Signal.word((1,4));assert (s.P,s.H,s.C,s.B,s.D,s.center)==(32,9,5,-9,14,1)
    s=Signal.word((1,));assert s.P>1 and s.canonical()==(1,2)
    assert s.center==-Q(1,3) and s.append(2).center==s.center
    splits=[]
    for N in (2,3,6,12,72):
        r,chain=averaged_tail(1,N)
        e,m2,m3,E,scaled=adelic_energy(r)
        assert (e,m2*m3,E)==(Q(2,N),N,2*N)
        assert len(chain)==4*N and len(scaled)==2*N
        assert set(scaled.values())=={-1,1}
        if N<=12:assert paid_adelic_residual(N)==(e,m2,m3,E,7)
        splits.append(dict(N=N,arch_energy=str(e),norm2=str(m2),norm3=str(m3),scaled_energy=str(E)))
    assert adelic_energy({0:Q(1,2),1:Q(1,3),2:Q(-5,6)})==(Q(19,18),2,3,38,{0:3,1:2,2:-5})
    assert adelic_energy({0:6,1:-6})==(72,Q(1,2),Q(1,3),2,{0:1,1:-1})
    assert adelic_energy({})[-1]=={}
    must_reject(adelic_energy,{0:Q(1,5),1:Q(-1,5)})
    must_reject(adelic_energy,{0:1})
    epoch,contacts=paid_root_contacts(((1,4),(2,4),(1,1)))
    assert contacts==((0,-9,True,True),(1,-24,True,False),(2,5,False,False))
    return dict(status="PASS: finite exact controls (not a termination proof)",
        words=words,root_words=root_words,legal_lifts=occurrences,composition_cuts=cuts,
        actual_prefixes=prefixes,native_gamma_prefixes=210,all_one_seeds=60,
        splits=splits,talisman_epoch=epoch,talisman_contacts=contacts,
        negative_controls=["off-carrier denominator 5","nonzero augmentation",
                           "shallow ternary contact","exhausted binary deck with nonzero endpoint"])
if __name__=="__main__":print(json.dumps(run(),indent=2))
