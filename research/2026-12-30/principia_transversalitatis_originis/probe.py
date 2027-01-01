"""Exact streaming original-zero source, backward branch and tagged controls.

Full replay --full emits each length-framed exact record as JSON lines.
Compact receipt alone is an audit digest, not a replacement for carries.
"""
import argparse,json,hashlib,sys
from dataclasses import dataclass,fields,is_dataclass
from fractions import Fraction as F
from math import floor,lcm,prod
from collections import deque
from observational_succ.talisman_origin_transversality import *
from observational_succ.talisman_chronological import epoch
from observational_succ.talisman_overlap import certified_bank
from observational_succ.talisman_origin_rigidity import word_aperture,flat_source
from observational_succ.talisman_transcendence import conductor_tower

@dataclass(frozen=True)
class State:
    n:int; D:int; scaled:int; ratio:int; increment:int; taps:tuple; force:F

def encode(v):
    if isinstance(v,F):return ["fraction",hex(v.numerator),hex(v.denominator)]
    if is_dataclass(v):return [type(v).__name__,[[f.name,encode(getattr(v,f.name))] for f in fields(v)]]
    if type(v) is int:return ["integer",hex(v)]
    if isinstance(v,(list,tuple)):return list(map(encode,v))
    if isinstance(v,dict):return {str(k):encode(x) for k,x in v.items()}
    if type(v) in (str,bool) or v is None:return v
    raise TypeError(type(v))

class Digest:
    def __init__(self,full=False,kind=""):
        self.h=hashlib.sha256();self.full=full;self.kind=kind
    def add(self,v):
        self.h.update(b"R")
        self._update(v)
        if self.full:print(json.dumps([self.kind,encode(v)],separators=(",",":")),flush=True)
    def _update(self,v):
        H=self.h
        if type(v) is int:
            b=abs(v).to_bytes(max(1,(abs(v).bit_length()+7)//8),"big")
            H.update(b"I-" if v<0 else b"I+");H.update(len(b).to_bytes(8,"big"));H.update(b)
        elif isinstance(v,F):
            H.update(b"F");self._update(v.numerator);self._update(v.denominator)
        elif is_dataclass(v):
            H.update(b"D");self._update(type(v).__name__);self._update(tuple((f.name,getattr(v,f.name)) for f in fields(v)))
        elif isinstance(v,(tuple,list)):
            H.update(b"L");H.update(len(v).to_bytes(8,"big"))
            for x in v:self._update(x)
        elif isinstance(v,dict):
            H.update(b"O");self._update(tuple(sorted((str(k),x) for k,x in v.items())))
        elif isinstance(v,str):
            b=v.encode();H.update(b"S");H.update(len(b).to_bytes(8,"big"));H.update(b)
        elif type(v) is bool:H.update(b"T" if v else b"B")
        elif v is None:H.update(b"N")
        else:raise TypeError(type(v))
    def value(self):return self.h.hexdigest()

def step(prev,n):
    taps=signed_taps(n);r=forcing(n);assert sum(taps,F(0))==r
    D=lcm(prev.D,r.denominator);ratio=D//prev.D;assert D%2
    inc=(D//r.denominator)*r.numerator
    return State(n,D,16*ratio*prev.scaled+inc,ratio,inc,taps,r)

def next_word(w,t,M):
    c,R=divmod(16*t.ratio*w.remainder+M*t.increment,t.D)
    q=16*w.quotient+c
    return Word(t.n,t.D,t.scaled,M,q,R,q%M),c

def completion_seam(w):
    R=w.remainder;D=w.D;M=w.M;n=w.clock
    if M*source_tail_budget(n).numerator*D < (D-R)*source_tail_budget(n).denominator:return 0
    for d in (8,16,32,64):
        lo,hi=tail_interval(n,d)
        if M*hi.numerator*D < (D-R)*hi.denominator:return 0
        if M*lo.numerator*D >= (D-R)*lo.denominator and M*hi<1:return 1
    raise ValueError("unresolved completion seam")

def branch_from_deque(buf,M):
    g=0
    for _,t in list(buf)[1:]:g=16*t.ratio*g+t.increment
    return historical_branch(buf[0][0],buf[-1][0],g)

def scan(start,B,L,M,H,end,full,name,*,code=None,lock=False):
    """Start with the supplied unwrapped entry, never reset a branch silently."""
    Dg=Digest(full,name+"_source");Bg=Digest(full,name+"_reverse")
    Sg=Digest(full,name+"_seams");h=radix_depth(M)
    w=raw_word(start.n,start.D,start.scaled,M);t=start
    buf=deque(maxlen=h+1);labels=[];seams=0;entry=None;early=None;checkpoints=0
    for n in range(start.n,end+1):
        if n!=start.n:
            t=step(t,n);w,carry=next_word(w,t,M)
        else:carry=None
        # Independent division checkpoints plus continuous exact recurrence.
        if n in (start.n,B//8,B,2*B-1,end) or n%1024==0:
            assert w==raw_word(n,t.D,t.scaled,M);checkpoints+=1
        if n%8192==0:print(name,n,file=sys.stderr,flush=True)
        Dg.add((t,w.quotient,w.remainder,carry))
        if n==B//8:early=t.D
        if n==B:entry=t
        buf.append((w,t))
        if len(buf)==h+1 and B<=buf[0][0].clock<2*B:
            Bg.add(branch_from_deque(buf,M))
        if B<=n<2*B:
            labels.append(w.residue)
            if code is not None:
                # Complete prefix certified in advance; raw/complete tail < next-digit margin.
                assert w.residue==code[n-B];seam=0
            elif lock:
                assert w.residue==M-1;seam=1
            else:seam=completion_seam(w)
            seams+=seam;Sg.add((n,w.quotient,w.remainder,seam))
    assert len(labels)==B and entry is not None
    cap=atlas_capital(labels,L,M,H)
    # Independent brute long-pair census, ordered conventions checked.
    count=sum(labels[i]==labels[j] for c in range(0,B,L) for i in range(c,c+L)
              for j in range(i+H+1,c+L))
    assert count==cap["matches"]
    Cg=Digest(full,name+"_score")
    for row in cap["marks"]:Cg.add(row)
    for row in (cap["products"],cap["capital"],cap["factor_histograms"]):Cg.add(row)
    ridge=max_ridge(labels,L)
    row=dict(charge=str(cap["charge"]),mu=str(cap["mu"]),ordered_long=2*count,
       capital_floor_log2=floor_log2(cap["capital"]),capital_gt_one=cap["capital"]>1,
       class_floor_log2=[floor_log2(x) for x in cap["products"]],seams=seams,
       longest_ridge=ridge,source_digest=Dg.value(),reverse_digest=Bg.value(),
       seam_digest=Sg.value(),score_digest=Cg.value(),checkpoints=checkpoints)
    return row,entry,early,t

def reserve(entry,early,B):
    D=entry.D;Q=prod(certified_bank(4*B))
    late=tuple(p for p in range(7*B+1,8*B+1) if p%8==5 and prime(p))
    for p in late:
        r=(p+3)//8
        assert D%p==0 and D%(p*p) and entry.scaled*pow(D//p,-1,p)%p==(-pow(16,B-r,p))%p
    P=prod(late);E=lcm(Q,early,P);assert D%E==0
    return E,D//E,late,Q

def shifted_entry(entry,x):
    assert entry.D%x.denominator==0
    return State(entry.n,entry.D,entry.scaled+x.numerator*(entry.D//x.denominator),
                 entry.ratio,entry.increment,entry.taps,entry.force)

def one(m,full):
    B,L,K=epoch(m);M=word_aperture(K);h=radix_depth(M);H=h
    print("native",B,L,M,file=sys.stderr,flush=True)
    end=2*B+h+12
    zero=State(0,1,0,1,0,(),F(0))
    native,entry,early,last=scan(zero,B,L,M,H,end,full,"native")
    E,S,late,Q=reserve(entry,early,B)
    den=last.D*16**(last.n-B)
    lo=F(last.scaled,den);hi=lo+source_tail_budget(end)/16**(end-B)
    digits,k,P=tagged_digits(B+h+1,h)
    x,w,interval=code_shift(lo,hi,S,digits)
    assert (entry.D*x)%E==0 and x%1
    assert M*source_tail_budget(B)<F(1,16)
    code=code_word_labels(digits,M,B)
    print("coded",B,"period",P,file=sys.stderr,flush=True)
    coded,_,_,_=scan(shifted_entry(entry,x),B,L,M,H,2*B+h-1,full,"coded",code=code)
    assert coded["longest_ridge"][0]+h-1<2*P
    # Certified positive-phase max lock, all completion seams +1.
    eps=forcing(2*B)/(64*16**(B-1))
    assert F(8,S)<=eps and hi-lo<=eps/4
    k0=floor(lo)+1;j=floor(S*(k0+eps/2-lo))
    if j%S==0:j-=1
    z=F(j,S);assert 0<lo+z-k0<=hi+z-k0<=eps
    assert z%1 and (entry.D*z)%E==0
    assert M*(source_tail_budget(B)+forcing(2*B)/64)<1
    print("lock",B,file=sys.stderr,flush=True)
    locked,_,_,_=scan(shifted_entry(entry,z),B,L,M,H,2*B+h-1,full,"lock",lock=True)
    assert F(locked["charge"])==M*F(locked["mu"])
    fiber=Digest(full,"fiber")
    for v in (entry,early,E,S,late,Q,lo,hi,digits,x,w,interval,z,k0,eps):fiber.add(v)
    return dict(B=B,L=L,M=M,H=H,K=K,S_bits=S.bit_length(),late=len(late),
      code_tag_digits=k,code_period=P,fiber_digest=fiber.value(),
      native=native,coded=coded,lock=locked)

def flat_probe(full):
    # Smaller exact RO hostile control: altered force remains explicitly marked.
    B,L,K=epoch(8);M=word_aperture(K);h=radix_depth(M)
    T=conductor_tower(1200);target,V=flat_source(T,32,2*B+h)
    Ws=tuple(raw_word(v.n,v.D,v.scaled,M) for v in V[B-1:2*B+h-1])
    wrong=0;paid=Digest(full,"flat_source")
    for i in range(B):
        a,b=Ws[i],Ws[i+h];g=0;native=0
        for n in range(a.clock+1,b.clock+1):
            t=T[n];v=V[n-1]
            g=16*t.ratio*g+int(t.D*v.modified_force)
            native=16*t.ratio*native+t.increment
        actual=historical_branch(a,b,g)
        try:historical_branch(a,b,native)
        except ValueError:wrong+=1
        paid.add((V[a.clock-1],actual,native))
    C=atlas_capital([w.residue for w in Ws[:B]],L,M,h)
    assert wrong>0
    paid.add((target,C))
    return dict(B=B,L=L,M=M,charge=str(C["charge"]),capital_floor_log2=floor_log2(C["capital"]),
                native_segment_rejections=wrong,digest=paid.value())

def main():
    p=argparse.ArgumentParser();p.add_argument("--scales",type=int,nargs="+",default=[14,15]);p.add_argument("--full",action="store_true");p.add_argument("--flat-only",action="store_true");args=p.parse_args()
    rows=dict(scales=[] if args.flat_only else [one(m,args.full) for m in args.scales],flat=flat_probe(args.full))
    print(json.dumps(rows,sort_keys=True,indent=2),file=sys.stderr if args.full else sys.stdout)
if __name__=="__main__":main()
