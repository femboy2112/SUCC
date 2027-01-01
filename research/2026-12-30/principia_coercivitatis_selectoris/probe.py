"""Exact source scanner. Compact marks reconstruct every carry; --full emits
each step, sorted gap bracket and source entry via the previous TO encoder.
"""
import argparse, importlib.util, json, sys
from fractions import Fraction as F
from math import floor
from pathlib import Path
from collections import Counter
from observational_succ.talisman_selector_coercivity import *
from observational_succ.talisman_chronological import epoch
from observational_succ.talisman_origin_rigidity import word_aperture, raw_word
from observational_succ.duck_bbp import source_tail_budget
p=Path(__file__).resolve().parent.parent/"principia_transversalitatis_originis"/"probe.py"
spec=importlib.util.spec_from_file_location("to_probe",p)
to=importlib.util.module_from_spec(spec);sys.modules[spec.name]=to;spec.loader.exec_module(to)

BITS=48; RBITS=32; P=1<<BITS
def fstr(v):
    return str(v)

class Atlas:
    def __init__(self,m,full,name):
        self.B,self.L,K=epoch(m);self.M=word_aperture(K);self.H=to.radix_depth(self.M)
        self.q,self.eta=parameters(self.L,self.M)
        self.phase=[];self.words=[];self.lo=self.hi=F(0);self.pairs=0;self.seams=0
        self.marks=to.Digest(full,name+"_rank");self.words_digest=to.Digest(full,name+"_words")
        self.worst=F(0);self.equal_floors=0
    def add(self,t,w,certified_seam=None):
        A=(t.D*w.residue+w.remainder)//self.M
        assert self.M*A==t.D*w.residue+w.remainder and 0<=A<t.D
        v=(A<<BITS)//t.D
        self.phase.append(v); self.words.append(w.residue)
        seam=to.completion_seam(w) if certified_seam is None else certified_seam
        self.seams+=seam
        self.words_digest.add((t.n,v,w.residue,seam))
        if len(self.phase)==self.L:
            lo,hi,marks=interval_score(self.phase,self.M,BITS,RBITS)
            self.equal_floors+=self.L-len(set(self.phase))
            self.lo+=lo;self.hi+=hi;self.worst=max(self.worst,hi)
            self.marks.add((t.n-self.L+1,tuple(self.phase),marks,lo,hi))
            h=self.H;w=self.words;L=self.L
            pairs=2*sum(w[i]==w[j] for i in range(L) for j in range(i+h+1,L))
            self.pairs+=pairs
            assert F(self.M*pairs,L*L)<=charge_bound(hi,L,self.M)
            self.phase=[];self.words=[]
    def result(self):
        B,L,M=self.B,self.L,self.M
        lo,hi=self.lo*L/B,self.hi*L/B
        charge=F(M*self.pairs,B*L); upper=charge_bound(hi,L,M)
        delta=source_tail_budget(B)
        factor=tail_factor(L,M,delta)
        return dict(B=B,L=L,M=M,q=self.q,H=self.H,eta=str(self.eta),
                    score_interval=[str(lo),str(hi)],bound=str(upper),charge=str(charge),
                    completed_interval=[str(lo/factor),str(hi*factor)],
                    tail_factor=str(factor),ordered_long=self.pairs,seams=self.seams,
                    worst_cell_upper=str(self.worst),tied_precision_floors=self.equal_floors,
                    rank_digest=self.marks.value(),word_digest=self.words_digest.value())

def native(scales,full):
    sets={m:Atlas(m,full,"native_"+str(m)) for m in scales}
    # Use one common M for this protocol; fail if changed.
    M=next(iter(sets.values())).M
    assert all(a.M==M for a in sets.values())
    end=max(a.B*2 for a in sets.values())+to.radix_depth(M)+12
    t=to.State(0,1,0,1,0,(),F(0));w=raw_word(0,1,0,M)
    tape=to.Digest(full,"native_source");tape.add((t,w))
    early=entry=last=None
    for n in range(1,end+1):
        t=to.step(t,n);w,c=to.next_word(w,t,M)
        # Full tape is a lossless recurrence: D, scaled, Q, R recovered
        # from initial record, ratio, original taps, force and signed carry.
        tape.add((n,t.ratio,t.taps,t.force,c))
        if n%8192==0 or n==end:
            assert w==raw_word(n,t.D,t.scaled,M)
            print("native",n,file=sys.stderr,flush=True)
        if n==2**14//8:early=t.D
        if n==2**14:entry=t
        if n==2**15+to.radix_depth(M)+12:last=t
        for a in sets.values():
            if a.B<=n<2*a.B:a.add(t,w)
    tape.add((t,w))
    return dict(rows=[a.result() for a in sets.values()],source_digest=tape.value()),entry,early,last

def control(m,entry,shift,full,name,code=None,lock=False):
    a=Atlas(m,full,name);t=to.shifted_entry(entry,shift);w=raw_word(t.n,t.D,t.scaled,a.M)
    tape=to.Digest(full,name+"_source");tape.add((t,w,shift))
    for n in range(a.B,2*a.B):
        if n!=a.B:
            t=to.step(t,n);w,c=to.next_word(w,t,a.M);tape.add((n,t.ratio,t.taps,t.force,c))
        if lock:
            assert w.residue==a.M-1
            a.add(t,w,1)
        elif code is not None:
            assert w.residue==code[n-a.B]
            a.add(t,w,0)
        else:a.add(t,w)
    assert w==raw_word(t.n,t.D,t.scaled,a.M);tape.add((t,w))
    return dict(a.result(),source_digest=tape.value())

def controls(entry,early,last,full):
    B,L,K=epoch(14);M=word_aperture(K);h=to.radix_depth(M)
    E,S,late,Q=to.reserve(entry,early,B)
    den=last.D*16**(last.n-B);lo=F(last.scaled,den)
    hi=lo+source_tail_budget(last.n)/16**(last.n-B)
    digits,k,period=to.tagged_digits(B+h+1,h)
    x,w,interval=to.code_shift(lo,hi,S,digits)
    assert x%1 and (entry.D*x)%E==0
    eps=to.forcing(2*B)/(64*16**(B-1))
    assert F(8,S)<=eps and hi-lo<=eps/4
    k0=floor(lo)+1;j=floor(S*(k0+eps/2-lo))
    if j%S==0:j-=1
    z=F(j,S);assert 0<lo+z-k0<=hi+z-k0<=eps and z%1 and (entry.D*z)%E==0
    cert=to.Digest(full,"control_origin")
    cert.add((entry,early,last,E,S,late,Q,lo,hi,digits,x,w,interval,z,k0,eps))
    print("coded",B,file=sys.stderr,flush=True)
    assert M*source_tail_budget(B)<F(1,16)
    code=to.code_word_labels(digits,M,B)
    coded=control(14,entry,x,full,"coded",code=code)
    print("locked",B,file=sys.stderr,flush=True)
    assert M*(source_tail_budget(B)+to.forcing(2*B)/64)<1
    lock=control(14,entry,z,full,"lock",lock=True)
    assert coded["seams"]==0 and lock["seams"]==B
    return dict(coded=coded,lock=lock,origin_digest=cert.value(),tag_period=period)

def main():
    p=argparse.ArgumentParser();p.add_argument("--scales",nargs="+",type=int,default=[14]);p.add_argument("--full",action="store_true");p.add_argument("--no-controls",action="store_true");a=p.parse_args()
    data,entry,early,last=native(a.scales,a.full)
    if not a.no_controls:data["controls"]=controls(entry,early,last,a.full)
    print(json.dumps(data,indent=2,sort_keys=True),file=sys.stderr if a.full else sys.stdout)
if __name__=="__main__":main()
