"""Causal rebasing and transported finite aperture decoders.

A common branch preserves the index; a selection changes its local chart.
Origin marks, base winding, affine map and all constraint receipts retained.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd,lcm
from observational_succ.talisman_aperture_decoder import (
    v2,affine_word,compile_history, gamma_word, decode_full_paid, gamma_force_replay)
from observational_succ.talisman_entanglement import nat_address,odd_arrow,lag_one,silent_parameter
from observational_succ.talisman_bridge_dynamics import report_motion,time_dirichlet,geometry_motion,STAR

def exponents(m):
    if type(m) is not int or m<1:raise ValueError("positive smooth modulus")
    b=v2(m);v=m//2**b;c=0
    while v%3==0:v//=3;c+=1
    if v!=1:raise ValueError("not a bipolar step")
    return b,c

def inv(a,m):return pow(a,-1,m) if m>1 else 0

@dataclass(frozen=True)
class Frame:
    root:int
    root_step:int
    base:int
    step:int
    offset:int=0
    stride:int=1
    clock:int=0
    A:int=0
    C:int=0
    def __post_init__(self):
        if any(type(x) is not int for x in (self.root,self.root_step,self.base,self.step,self.offset,self.stride,self.clock,self.A,self.C)):
            raise ValueError("integral frame")
        if min(self.root,self.base,self.root_step,self.step,self.stride)<1 or min(self.offset,self.clock,self.A,self.C)<0:
            raise ValueError("positive progression")
        if not self.root%2 or not self.base%2 or self.root_step%2 or self.step%2:raise ValueError("odd fibre")
        exponents(self.root_step);exponents(self.step);exponents(self.stride)
        if (2**self.A*self.base!=3**self.clock*(self.root+self.root_step*self.offset)+self.C or
            2**self.A*self.step!=3**self.clock*self.root_step*self.stride):
            raise ValueError("affine frame defect")
    @property
    def precision(self):return exponents(self.step)
    def value(self,j):
        if type(j) is not int or j<0:raise ValueError("natural local index")
        return self.base+self.step*j

def start(r,S):
    return Frame(r,S,r,S)

def from_decoder(D):
    r,S=D["origin_residue"],D["origin_step"]
    A,H,C=D["affine"][-1]
    return Frame(r,S,D["terminal_base"],D["terminal_step"],0,1,len(D["letters"]),A,C)

def select(T,K,z):
    exponents(K)
    if type(z) is not int or not 0<=z<K:raise ValueError("canonical index selection")
    U=Frame(T.root,T.root_step,T.base+T.step*z,T.step*K,
            T.offset+T.stride*z,T.stride*K,T.clock,T.A,T.C)
    return U

def common_clock(T):
    b,_=T.precision;a=v2(3*T.base+1)
    return a if a<b else None

def condition_letter(T,a):
    """Restrict local index by exact valuation, no hidden candidate input."""
    if type(a) is not int or a<1:raise ValueError("positive letter")
    b,_=T.precision;v=v2(3*T.base+1)
    if v<b:
        if a!=v:raise ValueError("incompatible common letter")
        K,z=1,0
    else:
        if a<b:raise ValueError("incompatible tail letter")
        K=2**(a+1-b)
        z=((2**(a-b)-(3*T.base+1)//2**b)*inv(3*T.step//2**b,K))%K
    U=select(T,K,z)
    assert common_clock(U)==a
    return U,dict(letter=a,local_offset=z,local_stride=K,old_precision=T.precision,
                  selected_precision=U.precision,dyadic_bits=K.bit_length()-1)

def advance(T,a=None):
    if a is None:
        a=common_clock(T)
        if a is None:raise ValueError("unpaid valuation")
    U,event=condition_letter(T,a)
    A=T.A+a;C=3*T.C+2**T.A
    V=Frame(T.root,T.root_step,(3*U.base+1)//2**a,3*U.step//2**a,
            U.offset,U.stride,T.clock+1,A,C)
    event.update(before=T,selected=U,after=V,unwrapped=(3*U.base+1,3*U.step),
                 gamma=(A,3**V.clock,C),mark=nat_address((23,T.clock,a)))
    return V,event

def pay_linear(T,p,d,residue,base,step):
    if p not in (2,3) or type(d) is not int or d<0 or type(residue) is not int or not 0<=residue<p**d:
        raise ValueError("finite report")
    q=p**d;g=gcd(q,step)
    if (residue-base)%g:raise ValueError("inconsistent observation")
    K=q//g;z=((residue-base)//g*inv(step//g,K))%K
    U=select(T,K,z)
    return U,dict(prime=p,depth=d,residue=residue,base=base,step=step,local_offset=z,
                  local_stride=K,before=T,after=U)

def observe(T,p,d,residue,*,kind="state",a=None,mark=0):
    if type(mark) is not int or mark<0:raise ValueError("natural observation mark")
    if kind=="state":base,step=T.base,T.step
    elif kind=="delta":
        if a is None:a=common_clock(T)
        if a is None or common_clock(T)!=a:raise ValueError("delta requires common paid letter")
        base=T.base-(3*T.base+1)//2**a;step=T.step-3*T.step//2**a
    else:raise ValueError("state or signed delta")
    U,E=pay_linear(T,p,d,residue,base,step)
    E.update(mark=mark,kind=kind,letter=a,clock=T.clock)
    return U,E

def target_rank(T,d,e):
    if any(type(x) is not int or x<0 for x in (d,e)):raise ValueError("natural depths")
    b,c=T.precision
    return 2**max(0,d-b)*3**max(0,e-c)

def residue(T,d,e,j):
    target_rank(T,d,e)
    y=T.value(j)
    return y%2**d,y%3**e

@dataclass(frozen=True)
class Decoder:
    """Fixed local index aperture; inverses transported rather than rebuilt."""
    u:int
    v:int
    b:int
    c:int
    i2:int
    i3:int
    unit3inv:int
    unit2inv:int
    @classmethod
    def build(cls,T,u,v):
        if any(type(x) is not int or x<0 for x in (u,v)):raise ValueError("natural decoder reserve")
        b,c=T.precision;q=2**u;r=3**v
        return cls(u,v,b,c,inv(3**c,q),inv(2**b,r),inv(3,q),inv(2,r))
    def transport(self,T,U):
        if (self.b,self.c)!=T.precision:raise ValueError("stale decoder frame")
        if (T.root,T.root_step)!=(U.root,U.root_step) or U.clock<T.clock or U.stride%T.stride or (U.offset-T.offset)%T.stride:
            raise ValueError("unrelated decoder frame")
        b,c=U.precision;q=2**self.u;r=3**self.v
        # c/b can grow or shrink. Use only powers of paid unit generators.
        dc=c-self.c;db=b-self.b
        i2=self.i2*pow(self.unit3inv if dc>=0 else 3,abs(dc),q)%q
        i3=self.i3*pow(self.unit2inv if db>=0 else 2,abs(db),r)%r
        return Decoder(self.u,self.v,b,c,i2,i3,self.unit3inv,self.unit2inv)
    def recover(self,T,d,e,report):
        R=target_rank(T,d,e)
        if T.precision!=(self.b,self.c):raise ValueError("stale decoder")
        j=max(0,d-self.b);k=max(0,e-self.c)
        if j>self.u or k>self.v:raise ValueError("unpaid decoder precision")
        vals=[]
        for p,s,n,x,I in ((2,self.b,d,report[0],self.i2),(3,self.c,e,report[1],self.i3)):
            if type(x) is not int or not 0<=x<p**n or (x-T.base)%p**min(s,n):
                raise ValueError("incompatible report")
            vals.append(((x-T.base)//p**s*I)%p**max(0,n-s) if n>s else 0)
        x,y=vals;h=x+2**j*((y-x)*pow(self.unit2inv,j,3**k)%3**k) if k else x
        assert 0<=h<R and residue(T,d,e,h)==report
        return h

def cache(T,U,M,h):
    """Transport a paid ORIGINAL/local index residue through selection.
    The new local index loses precision by exact gcd division."""
    exponents(M)
    if not 0<=h<M or (U.root,U.root_step)!=(T.root,T.root_step) or U.stride%T.stride or (U.offset-T.offset)%T.stride:
        raise ValueError("incompatible index cache")
    K=U.stride//T.stride;z=(U.offset-T.offset)//T.stride
    if not 0<=z<K:raise ValueError("non-descendant index")
    g=gcd(M,K)
    if (h-z)%g:raise ValueError("contradictory cache")
    N=M//g;j=((h-z)//g*inv(K//g,N))%N
    return dict(old_modulus=M,old_residue=h,new_modulus=N,new_residue=j,
                selector_stride=K,selector_offset=z,spent_overlap=g)

def wallet(T,letters,targets=()):
    """Exact initial index reserve for whole word + scheduled target reports.
    Word is a supplied plan/actual retrospective word, not predicted."""
    letters=tuple(letters);rows=affine_word(letters);b,c=T.precision
    A=rows[-1][0];u=max(0,A+1-b);v=0;trace=[]
    for i,d,e in targets:
        if type(i) is not int or not 0<=i<=len(letters) or any(type(x) is not int or x<0 for x in (d,e)):
            raise ValueError("paid scheduled target")
        U=max(0,rows[i][0]+d-b);V=max(0,e-c-i)
        u=max(u,U);v=max(v,V);trace.append((i,d,e,U,V))
    # Conditional on the word being feasible; reject incompatible.
    Y=T
    for a in letters:Y,_=advance(Y,a)
    assert Y.stride//T.stride==2**max(0,A+1-b)
    return dict(dyadic=u,ternary=v,modulus=2**u*3**v,word_bits=max(0,A+1-b),
                final_frame=Y,targets=tuple(trace))

def predict_with_cache(T,M,h,n,targets=()):
    """Forward only, no actual state/letter in the predictor. Stop at first
    unresolved valuation or scheduled target; record previously paid budget."""
    exponents(M)
    if not 0<=h<M or type(n) is not int or n<0:raise ValueError("finite cache")
    U=select(T,M,h);out=[];reports=[]
    schedule={}
    for i,d,e in targets:
        if not 0<=i<=n:raise ValueError("unpaid target clock")
        target_rank(U,d,e);schedule.setdefault(i,[]).append((d,e))
    for i in range(n+1):
        for d,e in schedule.get(i,()):
            R=target_rank(U,d,e)
            if R!=1:return dict(status="target debt",clock=i,rank=R,frame=U,events=tuple(out),reports=tuple(reports))
            reports.append((i,d,e,residue(U,d,e,0)))
        if i==n:break
        a=common_clock(U)
        if a is None:return dict(status="valuation debt",clock=i,frame=U,events=tuple(out),reports=tuple(reports))
        U,E=advance(U,a);out.append(E)
    return dict(status="complete",clock=n,frame=U,events=tuple(out),reports=tuple(reports))

def cohort_motion(T,U,d,e,D,E,*,limit=256):
    """Same uniform finite index cohort, no selection or reweighting."""
    if T.offset!=U.offset or T.stride!=U.stride or (T.root,T.root_step)!=(U.root,U.root_step):
        raise ValueError("selection changes cohort")
    R=target_rank(T,d,e);S=target_rank(U,D,E);N=lcm(R,S)
    if N>limit:raise ValueError("unpaid finite reference cohort")
    marks=[nat_address((24,i)) for i in range(N)]
    # Integer labels are injective encodings of the actual bipolar reports.
    def labels(V,a,b):return {m:x+2**a*y for i,m in enumerate(marks) for x,y in (residue(V,a,b,i),)}
    A=labels(T,d,e);B=labels(U,D,E);q=max(2**d*3**e,2**D*3**E)
    C=report_motion(A,B,q,dict(zip(marks,range(N))))
    assert C["purities"]==(F(1,R),F(1,S),F(1,N))
    assert C["mergers"]==N*N*(F(1,S)-F(1,N)) and C["splits"]==N*N*(F(1,R)-F(1,N))
    return dict(R=R,S=S,joint=N,shared=gcd(R,S),motion=C,lag_coordinate="declared index, not actual PP chronology")

def native_rz(t,d,e):
    """Actual marked PP comparison population through literal chronology.
    Separate equality check via rebased signed K, including excluded pairs."""
    n=len(t["letters"]);x=t["states"];a=t["letters"];q=2**d*3**e
    marks=[nat_address((25,i)) for i in range(n)]
    A={m:x[i]%q for i,m in enumerate(marks)};B={m:x[i+1]%q for i,m in enumerate(marks)}
    excluded=tuple((m,z) for i,m in enumerate(marks) for j,z in enumerate(marks) if abs(i-j)==1)
    C=report_motion(A,B,q,dict(zip(marks,range(n))),excluded=excluded)
    rows=[]
    for i,m in enumerate(marks):
        for j,z in enumerate(marks):
            if i==j:continue
            c=min(a[i],a[j]);delta=x[i]-x[j]
            K=(2**a[j]-2**c)*x[j+1]-(2**a[i]-2**c)*x[i+1]
            F0=3*delta+K
            assert F0==2**c*(x[i+1]-x[j+1])
            assert (F0%(q*2**c)==0)==(B[m]==B[z])
            rows.append((m,z,i,j,c,delta,K,F0,int(A[m]==A[z]),int(B[m]==B[z]),(m,z) in excluded))
    assert sum(r[9]-r[8] for r in rows)==C["mergers"]-C["splits"]
    return dict(motion=C,pairs=tuple(rows),lag_s1=time_dirichlet(C,1),remaining_s1=time_dirichlet(C,1,remaining=True))

def gamma_rebase(last):
    """Independent native BBP force chronology; affine offset comparison,
    not a common physical/source identification with PP."""
    T=gamma_force_replay(last);r=F(0);S=1;rows=[]
    for event in T["replay"]:
        old=r;r=16*r+event["force"];S*=16
        assert r==event["unwrapped"]
        rows.append(dict(mark=event["mark"],clock=event["clock"],before=old,after=r,step=S,
                         force=event["force"],source=event))
    return dict(source=T,rebasing=tuple(rows))

def online_decode(T,n,targets,read_digit,budget):
    """On-demand original-index digits. Exactly one paid digit per call;
    no hidden actual state or future word supplied to the algorithm."""
    if type(n) is not int or n<0 or type(budget) is not int or budget<0:raise ValueError("finite paid bounds")
    S={};U=T;events=[];reports=[];digits=[]
    for i,d,e in targets:
        if type(i) is not int or not 0<=i<=n:raise ValueError("target clock")
        target_rank(U,d,e);S.setdefault(i,[]).append((d,e))
    def buy(p):
        nonlocal U
        if len(digits)>=budget:return False
        K=U.stride//T.stride;z=(U.offset-T.offset)//T.stride
        u,v=exponents(K);k=u if p==2 else v
        d=read_digit(p,k)
        if type(d) is not int or not 0<=d<p:raise ValueError("unpaid digit")
        j=((d-z//p**k)*inv(K//p**k,p))%p
        V=select(U,p,j);digits.append(dict(mark=nat_address((26,p,k)),prime=p,position=k,digit=d,
                       selection=j,before=U,after=V));U=V
        return True
    def result(status,i):
        return dict(status=status,clock=i,frame=U,events=tuple(events),letters=tuple(x["letter"] for x in events),
                    reports=tuple(reports),digits=tuple(digits),spent=exponents(U.stride//T.stride))
    for i in range(n+1):
        for d,e in S.get(i,()):
            for p,goal in ((2,d),(3,e)):
                j=0 if p==2 else 1
                while U.precision[j]<goal:
                    if not buy(p):return result("target debt",i)
            reports.append((i,d,e,residue(U,d,e,0)))
        if i==n:break
        while common_clock(U) is None:
            if not buy(2):return result("valuation debt",i)
        U,E=advance(U);events.append(E)
    return result("complete",n)

def stream_history(x,n,d,e):
    """Instrument generates only paid reports; online local compiler agrees
    with parent global pullback at every boundary. Retains all actual tape."""
    from observational_succ.talisman_aperture_decoder import Report
    t=lag_one(x,n);g=gamma_word(t["C_impulse_delta"],t["B_impulse_delta"])
    if g["letters"] is None:g=gamma_word(t["C_impulse_delta"],t["B_impulse_delta"],t["letters"][0])
    a=g["letters"];assert a==t["letters"];T=start(1,2);reports=[];events=[];dec=Decoder.build(T,5,5)
    for i in range(n+1):
        for p,k in ((2,d),(3,e)):
            r=Report(nat_address((27,i,0,p)),i,"state",p,k,t["states"][i]%p**k)
            U,E=observe(T,p,k,r.residue,mark=r.mark);dec=dec.transport(T,U);T=U;events.append(E);reports.append(r)
        Q=compile_history(a[:i],reports)
        assert (T.root+T.root_step*T.offset,T.root_step*T.stride,T.base,T.step)==(Q["origin_residue"],Q["origin_step"],Q["terminal_base"],Q["terminal_step"])
        b,c=T.precision
        h=(x-T.root-T.root_step*T.offset)//(T.root_step*T.stride)
        z=residue(T,b+3,c+2,h)
        assert dec.recover(T,b+3,c+2,z)==h%(8*9)
        if i==n:break
        U,E=condition_letter(T,a[i]);dec=dec.transport(T,U);T=U;events.append(dict(condition=E,frame=U))
        for p,k in ((2,d),(3,e)):
            delta=t["states"][i]-t["states"][i+1]
            r=Report(nat_address((27,i,1,p)),i,"delta",p,k,delta%p**k)
            U,E=observe(T,p,k,r.residue,kind="delta",a=a[i],mark=r.mark);dec=dec.transport(T,U);T=U;events.append(E);reports.append(r)
        U,E=advance(T);dec=dec.transport(T,U);T=U;events.append(E)
    return dict(source=t,gamma=g,frame=T,reports=tuple(reports),events=tuple(events),decoder=dec)

def exact_restart(C,B,deltas,steps):
    """Exact past observations only. Once origin is decoded, no new external
    digit/letter oracle is needed for any specified finite forward extension.
    Arithmetic work and bit widths remain explicit, not constant-cost."""
    if type(steps) is not int or steps<0:raise ValueError("finite extension")
    D=decode_full_paid(C,B,deltas)
    if D["status"]!="decoded":return dict(status="unresolved paid history",decoder=D)
    y=D["terminal"];rows=[];base=len(D["states"])-1
    for i in range(steps):
        a,x=odd_arrow(y);rows.append(dict(mark=nat_address((28,base+i)),clock=base+i,
               before=y,after=x,letter=a,unwrapped=3*y+1,bit_width=(y.bit_length(),x.bit_length())))
        y=x
    return dict(status="complete",decoder=D,predicted=tuple(rows),external_reads=0,terminal=y)
