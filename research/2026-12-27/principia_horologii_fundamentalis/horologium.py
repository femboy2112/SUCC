"""Ground-clock quotient, marked clock frames and exact self-indexed fibers."""
from pathlib import Path
from dataclasses import dataclass
from fractions import Fraction as Q
import sys
RB=Path(__file__).resolve().parents[1]/"principia_regenerationis_bipolaris"
sys.path.insert(0,str(RB))
from regeneration import check,Signal,v,actual_step,fast_step,backward,paid_ternary,gamma
sys.path.remove(str(RB))

@dataclass(frozen=True)
class Clock:
    H:int=0
    M:int=0
    V:int=0
    @property
    def G(self):return self.H-self.M
    @property
    def D(self):return self.V-2*self.H
    @property
    def inclusive(self):return self.H+1
    def __add__(self,o):return Clock(self.H+o.H,self.M+o.M,self.V+o.V)
    def __sub__(self,o):return Clock(self.H-o.H,self.M-o.M,self.V-o.V)
    def row(self):return dict(H=self.H,M=self.M,V=self.V,G=self.G,D=self.D)

def letter(a):
    if type(a) is not int or a<1:raise ValueError("positive valuation")
    return Clock(1,int(a!=2),a)

def clock(w):
    c=Clock()
    for a in w:c=c+letter(a)
    return c

def realize_clock(G,M,D):
    """Exact image monoid of the three aggregate clocks, not a unique word."""
    if any(type(t) is not int for t in (G,M,D)) or G<0 or M<0:return None
    if M==0:return (2,)*G if D==0 else None
    r=D+M
    if r<0 or r==1:return None
    w=(2,)*G+(1,)*(M if r==0 else M-1)
    if r:w+=(r+1,)
    assert (clock(w).G,clock(w).M,clock(w).D)==(G,M,D)
    return w

def ground_key(x):
    check(x)
    if x==1:return (0,0)
    b,m=v(x-1,2),v(x-1,3);q=(x-1)//(2**b*3**m)
    return b+2*m,q

def ground_chain(x):
    e,q=ground_key(x)
    if e==0:return (1,)
    states=tuple(1+2**(e-2*j)*3**j*q for j in range((e-1)//2+1))
    assert x in states
    return states

def ground_project(x):
    check(x)
    if x==1:return 1
    e,q=ground_key(x);k=(e-1)//2
    return 1+2**(e-2*k)*3**k*q

def quotient_step(x):
    """One mismatch on the canonical ground terminal; root cut."""
    z=ground_project(x)
    if z==1:return None
    a,y=actual_step(z);assert a!=2
    return dict(terminal=z,a=a,arrival=y,next_terminal=ground_project(y),
                next_key=ground_key(y))

def inverse_rail(y,a):
    check(y)
    if a<1:raise ValueError("positive valuation")
    x,r=divmod(2**a*y-1,3)
    if r:raise ValueError("illegal inverse")
    assert actual_step(x)==(a,y)
    return x

def rooted_trace(x,limit):
    check(x)
    if limit<0:raise ValueError("nonnegative horizon")
    states=[x];w=[]
    for _ in range(limit):
        if states[-1]==1:break
        a,z=actual_step(states[-1]);w.append(a);states.append(z)
    return states,tuple(w),states[-1]==1

def clock_capped(x,limit,memo):
    """Exact suffix costs if witnessed, otherwise None at bounded horizon."""
    check(x);source=x;w=[]
    while x not in memo and len(w)<limit:
        a,z=fast_step(x);w.append((x,a));x=z
    if x not in memo:return None
    c=memo[x]
    for x,a in reversed(w):
        c=c+letter(a);memo[x]=c
    return memo[source]

def suffix_frames(y,c):
    """Predeclared frames: mismatch raw; matched inclusive/binary; matched shear."""
    check(y)
    if y==1:raise ValueError("nontrivial suffix")
    a2,z=fast_step(y)
    raw=(c.H==y-1 and z-c.M==1 and y%3!=0)
    matched=c.H==y-2 and y%3==1
    binary=matched and z==c.V
    shear=matched and z==y+c.M
    return dict(y=y,z=z,a2=a2,**c.row(),raw_mismatch=raw,
                matched_binary=binary,matched_shear=shear,
                frame_residual=c.V-c.H-c.M-2)

def suffix_scan(Y):
    memo={1:Clock()};first=[];reject=0;exact=0
    for y in range(3,Y+1,2):
        c=clock_capped(y,y-1,memo)
        if c is None:reject+=1;continue
        exact+=1
        if c.H in (y-1,y-2):first.append(suffix_frames(y,c))
    return dict(Y=Y,examined=(Y-1)//2,exact=exact,rejected_by_time=reject,rows=first)

def frame_source(x,c,kind):
    a,y=fast_step(x)
    if y==1:return False
    _,z=fast_step(y);suffix=c-letter(a)
    assert suffix.H>=1
    if kind=="raw_mismatch":return a!=2 and (y,z)==(c.H,c.M)
    if kind=="matched_binary":return a==2 and (y,z)==(c.H+1,c.V-2)
    if kind=="matched_shear":return a==2 and (y,z)==(c.H+1,c.H+1+c.M)
    if kind=="normalized_binary":return (y,z)==(suffix.H+2,suffix.V)
    raise ValueError("unknown frame")

def gamma_trace(x,n):
    states,w,root=rooted_trace(x,n)
    P=1;H3=1;raw=[x-1];scaled=[Q(x-1)];actual=[x-1];mismatch_inputs=[Q(x-1)];mismatch_outputs=[Q(x-1)]
    rows=[];previous=Clock();totals=[Clock()]
    for i,(a,z) in enumerate(zip(w,states[1:])):
        J=P*(4-2**a);raw.append(J);H3*=3;P*=2**a
        actual.append(P*(z-1));scaled.append(Q(P*(z-1),H3))
        assert scaled[-1]-scaled[-2]==Q(J,H3)
        if a==2:assert J==0 and scaled[-1]==scaled[-2]
        else:mismatch_inputs.append(Q(J,H3));mismatch_outputs.append(scaled[-1])
        previous=previous+letter(a);totals.append(previous)
        rows.append(dict(i=i+1,x=states[i],z=z,a=a,P=P,H3=H3,J=J,clock=previous.row(),quotient=ground_key(z)))
    assert gamma(raw,1,3)==tuple(actual)
    assert gamma(actual,-1,3)==tuple(raw)
    assert gamma(mismatch_inputs,1,1)==tuple(mismatch_outputs)
    assert gamma(mismatch_outputs,-1,1)==tuple(mismatch_inputs)
    assert gamma(gamma(raw,Q(3,2),3),Q(-3,2),3)==tuple(raw)
    for f in ("H","M","V"):
        assert gamma([0]+[getattr(letter(a),f) for a in w],1,1)==tuple(getattr(t,f) for t in totals)
    s=Signal.word(w);s.native()
    assert s.H*x+s.C==s.P*states[-1] and s.P==P and s.H==H3
    assert s.H*(x-1)+2*s.B==P*(states[-1]-1)
    assert backward(states[-1],w)[-1]==x
    return dict(x=x,states=states,w=w,root=root,clock=clock(w).row(),rows=rows,
                raw=raw,outputs=actual,scaled=list(map(str,scaled)),
                compressed_inputs=list(map(str,mismatch_inputs)),compressed_outputs=list(map(str,mismatch_outputs)),
                signal=dict(w=s.w,P=s.P,H=s.H,C=s.C,B=s.B,D=s.D))

def frame_fiber(y,word_limit=10):
    check(y)
    c=clock_capped(y,word_limit,{1:Clock()})
    if c is None:raise ValueError("rooted suffix not certified")
    result=[]
    for a in range(1,13):
        if (2**a*y-1)%3:continue
        x=inverse_rail(y,a)
        if x==1:continue # ground oscillator reference, not a root-cut entrance
        cx=c+letter(a)
        result.append(dict(x=x,a=a,y=y,clock=cx.row(),suffix=(cx-letter(a)).row(),
                           frames={k:frame_source(x,cx,k) for k in ("raw_mismatch","matched_binary","matched_shear","normalized_binary")} if y>1 else {}))
    return result
