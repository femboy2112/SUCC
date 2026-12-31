"""History-only aperture decoder, native signed Gamma lane inverse and Zeno chart.

All reports are supplied observations, never read from hidden seed marks.
No convergence, free precision, physical state or cross-source identity.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import lcm
from observational_succ.talisman_entanglement import nat_address, odd_arrow, lag_one
from observational_succ.talisman_bridge_dynamics import inverse_pp
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_overlap import signed_taps

def pow2log(x):
    if type(x) is not int or x<=0 or x&(x-1):raise ValueError("not a positive power of two")
    return x.bit_length()-1

def v2(x):
    if not x:raise ValueError("zero valuation not finite")
    z=abs(x);return (z&-z).bit_length()-1

def gamma_word(C,B,anchor=None):
    """Decode a_0,...,a_T from DIFFERENCE impulse lanes, not frames/states.
    At all-zero difference, one separately paid clock is necessary.
    """
    C=tuple(C);B=tuple(B)
    if not C or len(C)!=len(B) or C[0]!=0 or B[0]!=0 or any(type(x) is not int for x in C+B):
        raise ValueError("aligned signed impulse lanes required")
    D=[0]
    for j in range(1,len(B)):
        if C[j]!=D[-1]:raise ValueError("Gamma clock coherence defect")
        D.append(4*D[-1]-2*B[j])
    first=next(((j,z) for j,z in enumerate(D) if z),None)
    if anchor is not None and (type(anchor) is not int or anchor<1):raise ValueError("positive clock anchor")
    if first:
        j,z=first;v=v2(z);g=pow2log((abs(z)>>v)+1)
        numerator=v+(g if z>0 else 0)
        if numerator%j:raise ValueError("incompatible clock exponent")
        a0=numerator//j
        if a0<1 or (anchor is not None and anchor!=a0):raise ValueError("clock anchor mismatch")
    elif anchor is not None:a0=anchor
    else:return dict(status="constant-word ambiguity",D=tuple(D),letters=None,first=None,
                     C=C,B=B,anchor=None)
    letters=[a0];S=0
    for j,z in enumerate(D[1:],1):
        if z%2**S:raise ValueError("unpaid integral difference")
        a=pow2log(2**a0-z//2**S)
        if a<1:raise ValueError("nonpositive valuation")
        letters.append(a);S+=a
    P=Q=1
    for j,(a,b) in enumerate(zip(letters,letters[1:]),1):
        if P-Q!=D[j-1] or P*(2-2**(a-1))-Q*(2-2**(b-1))!=B[j]:
            raise ValueError("signed Gamma replay mismatch")
        P*=2**a;Q*=2**b
        if P-Q!=D[j]:raise ValueError("Gamma difference replay mismatch")
    return dict(status="decoded",D=tuple(D),letters=tuple(letters),first=first,
                C=C,B=B,anchor=anchor)

def affine_word(letters):
    A=C=0;H=1;rows=[(A,H,C)]
    for a in letters:
        if type(a) is not int or a<1:raise ValueError("positive valuation word")
        C=3*C+2**A;A+=a;H*=3;rows.append((A,H,C))
    return tuple(rows)

def word_origin(letters):
    """Every finite positive word is a nonempty cylinder, without a seed."""
    A,H,C=affine_word(letters)[-1];m=2**(A+1)
    return ((2**A-C)*pow(H,-1,m))%m,m

@dataclass(frozen=True)
class Report:
    mark:int
    clock:int
    kind:str
    prime:int
    depth:int
    residue:int
    def __post_init__(self):
        if (type(self.mark) is not int or self.mark<0 or type(self.clock) is not int or self.clock<0
            or self.kind not in ("state","delta") or self.prime not in (2,3)
            or type(self.depth) is not int or self.depth<0 or type(self.residue) is not int
            or not 0<=self.residue<self.prime**self.depth):
            raise ValueError("invalid marked finite report")

def pullback(letters,rows,r):
    i=r.clock
    if i>=len(rows) or (r.kind=="delta" and i>=len(letters)):raise ValueError("unpaid clock")
    A,H,C=rows[i];P=2**A;p=r.prime;d=r.depth
    if r.kind=="state":
        alpha=1;rhs=P*r.residue-C;dyadic=A+d
    else:
        a=letters[i];alpha=2**a-3
        rhs=P*(2**a*r.residue+1)-alpha*C;dyadic=A+a+d
    if p==2:
        e=dyadic;q=2**e
        u=rhs*pow(alpha*H,-1,q)%q if q>1 else 0
    else:
        if rhs%3**min(i,d):raise ValueError("inconsistent ramified ternary report")
        e=max(0,d-i);q=3**e
        u=(rhs//3**i)*pow(alpha,-1,q)%q if q>1 else 0
    return dict(mark=r.mark,report=r,coefficient=alpha*H,rhs=rhs,pullback_depth=e,
                pullback_residue=u)

def compile_history(letters,reports):
    """Sharp finite universal decoder. Result is all positive seeds consistent
    with the word and paid reports; no source ID or actual endpoint read.
    """
    letters=tuple(letters);reports=tuple(reports);rows=affine_word(letters)
    if len({r.mark for r in reports})!=len(reports):raise ValueError("duplicate report mark")
    r,m=word_origin(letters);two=(m.bit_length()-1,r);three=(0,0);constraints=[]
    for r in reports:
        c=pullback(letters,rows,r);e,u=c["pullback_depth"],c["pullback_residue"];p=r.prime
        old=two if p==2 else three
        if (old[1]-u)%p**min(old[0],e):raise ValueError("contradictory historical observation")
        best=(e,u) if e>old[0] else old
        if p==2:two=best
        else:three=best
        constraints.append(c)
    b,u=two; e,v=three;L=2**b*3**e
    x=u+2**b*((v-u)*pow(2**b,-1,3**e)%3**e) if e else u
    A,H,C=rows[-1];y=(H*x+C)//2**A;step=H*(L//2**A)
    assert 0<x<L and x%2 and (H*x+C)%2**A==0 and y%2
    return dict(letters=letters,affine=rows,reports=reports,constraints=tuple(constraints),
                origin_residue=x,origin_step=L,origin_exponents=(b,e),terminal_base=y,
                terminal_step=step,terminal_exponents=(b-A,e+len(letters)))

def target(D,d,e):
    """Exact quotient and concealed index: h mod rank selects terminal residue."""
    if any(type(z) is not int or z<0 for z in (d,e)):raise ValueError("natural target aperture")
    b,c=D["terminal_exponents"];j=max(0,d-b);k=max(0,e-c);R=2**j*3**k
    return dict(aperture=(d,e),remaining_exponents=(j,k),rank=R,unique=R==1,
                paid_terminal_exponents=(b,c),base=(D["terminal_base"]%2**d,D["terminal_base"]%3**e))

def target_residue(D,d,e,index=0):
    T=target(D,d,e)
    if type(index) is not int or not 0<=index<T["rank"]:raise ValueError("unpaid concealed index")
    y=D["terminal_base"]+D["terminal_step"]*index
    return (y%2**d,y%3**e)

def recover_index(D,d,e,report):
    """Only when target residue itself (or equivalent phase) is paid."""
    j,k=target(D,d,e)["remaining_exponents"];y=D["terminal_base"];s=D["terminal_step"]
    b,c=D["terminal_exponents"];vals=[]
    for p,a,n,v in ((2,b,d,report[0]),(3,c,e,report[1])):
        if type(v) is not int or not 0<=v<p**n or (v-y)%p**min(a,n):raise ValueError("impossible terminal report")
        r=max(0,n-a);vals.append(((v-y)//p**a*pow(s//p**a,-1,p**r)%p**r) if r else 0)
    u,v=vals;return u+2**j*((v-u)*pow(2**j,-1,3**k)%3**k) if k else u

def bounded_origin(D,lo,hi):
    """Independent exact source bound (not computed from hidden seed)."""
    if any(type(z) is not int for z in (lo,hi)) or not 1<=lo<=hi:raise ValueError("positive interval")
    r,L=D["origin_residue"],D["origin_step"]
    a=max(0,-((r-lo)//L));b=(hi-r)//L;count=max(0,b-a+1)
    return dict(count=count,index_interval=(a,b),origin=r+L*a if count==1 else None,
                terminal=D["terminal_base"]+D["terminal_step"]*a if count==1 else None)

def exact_delta_origin(letters,i,delta):
    """Use a separately paid exact signed PP difference, not the next state."""
    letters=tuple(letters);rows=affine_word(letters)
    if type(i) is not int or not 0<=i<len(letters) or type(delta) is not int:raise ValueError("unpaid exact transverse report")
    a=letters[i];alpha=2**a-3;num=2**a*delta+1
    if num%alpha:raise ValueError("nonintegral transverse inverse")
    x=num//alpha;A,H,C=rows[i];z=2**A*x-C
    if z%H or z//H<1 or z//H%2==0:raise ValueError("nonintegral origin inverse")
    origin=z//H;y=origin
    for j,b in enumerate(letters):
        c,next_y=odd_arrow(y)
        if c!=b or (j==i and y-next_y!=delta):raise ValueError("inconsistent word or impulse")
        y=next_y
    return dict(origin=origin,terminal=y,clock=i,delta=delta,letter=a)

def paid_reports(tape,n,depth,*,delta=False,indices=None):
    """Instrument only: source tape used to generate reports, never decoder input.
    Opaque local observation marks do not encode the origin seed.
    """
    I=range(n if delta else n+1) if indices is None else tuple(indices)
    return tuple(Report(nat_address((19,int(delta),i,p,depth)),i,"delta" if delta else "state",
                  p,depth,(tape["states"][i]-tape["states"][i+1] if delta else tape["states"][i])%p**depth)
                 for i in I for p in (2,3))

def native_decoder(x,n,d,*,extra=0):
    """Compare actual source history with a blind decoder. No future report in
    the prediction input; the next valuation is explicitly paid separately.
    """
    if n<1 or d<1 or extra<0:raise ValueError("positive clock/aperture")
    t=lag_one(x,n);g=gamma_word(t["C_impulse_delta"],t["B_impulse_delta"])
    anchor=False
    if g["letters"] is None:
        g=gamma_word(t["C_impulse_delta"],t["B_impulse_delta"],t["letters"][0]);anchor=True
    assert g["letters"]==t["letters"]
    a=g["letters"];cur=a[:n];nextword=a[:n+1]
    # The last paid delta is the n-1 -> n edge; no delta at n.
    init=paid_reports(t,n,d,indices=(0,))
    states=paid_reports(t,n,d)
    deltas=paid_reports(t,n,d,delta=True)
    anchor_reports=paid_reports(t,n,d+extra,indices=(0,))
    cases={}
    for name,word,report in (
        ("initial_current",cur,init),("states_current",cur,states),
        ("deltas_current",cur,init+deltas),("states_next",nextword,states),
        ("deltas_next",nextword,init+deltas),("precise_anchor_next",nextword,anchor_reports)):
        D=compile_history(word,report);clock=len(word);y=t["states"][clock];z=t["states"][0]
        assert (z-D["origin_residue"])%D["origin_step"]==0
        h=(z-D["origin_residue"])//D["origin_step"]
        assert y==D["terminal_base"]+D["terminal_step"]*h
        T=target(D,d,d);index=h%T["rank"];actual=(y%2**d,y%3**d)
        assert target_residue(D,d,d,index)==actual and recover_index(D,d,d,actual)==index
        cases[name]=dict(decoder=D,target=T,actual_index_for_validation=index,
                         actual_report_for_validation=actual)
    i=n//2;exact=exact_delta_origin(a,i,t["states"][i]-t["states"][i+1])
    assert exact["origin"]==x and exact["terminal"]==t["states"][n+1]
    return dict(source=t,gamma=g,anchor_required=anchor,cases=cases,exact_paid_transverse=exact)

def gamma_force_replay(last):
    """Separate actual BBP original-zero source. Rebuild exact scaled history
    from four signed taps only, validate against authentic conductor tape.
    """
    if type(last) is not int or last<0:raise ValueError("natural raw clock")
    U=F(0);D=1;out=[]
    for i in range(1,last+1):
        taps=signed_taps(i);f=sum(taps,F(0));Q=lcm(D,f.denominator);V=16*U+f
        assert (Q*V).denominator==(Q*f).denominator==1
        out.append(dict(mark=nat_address((20,0,i)),clock=i,taps=taps,force=f,conductor=Q,
                        scaled=int(Q*V),incoming=U,unwrapped=V,increment=int(Q*f)))
        D,U=Q,V
    t=conductor_tower(last)
    for r,v in zip(out,t[1:]):
        assert (r["conductor"],r["scaled"],r["increment"],r["force"])==(v.D,v.scaled,v.increment,v.force)
    return dict(source=t,replay=tuple(out))

def gamma_cell(n):
    """Prefix-free natural address in a dyadic continuum cell (Elias gamma
    code of n+1; distinct from analytic/source Gamma). Exact rational cell.
    """
    if type(n) is not int or n<0:raise ValueError("natural address")
    m=n+1;L=m.bit_length();k=2*L-1;lo=F(m,2**k);hi=lo+F(1,2**k)
    return dict(address=n,length=k,low=lo,high=hi,center=(lo+hi)/2)

def decode_cell(z):
    z=F(z)
    if not 0<z<1:raise ValueError("interior continuum address required")
    zeros=0;t=z
    while t< F(1,2):t*=2;zeros+=1
    k=2*zeros+1;m=z*2**k;n=m.numerator//m.denominator-1
    c=gamma_cell(n)
    if not c["low"]<=z<c["high"]:raise ValueError("invalid code")
    return n

def zeno_step(x,*,materialize_limit=1024):
    """Exact branch conjugacy u=1-2^-x. Exponents retained even when a huge
    dyadic rational would be wasteful. No uniform continuous limit at u=1.
    """
    a,y=odd_arrow(x)
    assert 2**a*y==3*x+1
    result=dict(input=x,letter=a,output=y,tail_exponents=(x,y),power_equation=(3*x+1,2**a*y))
    if max(x,y)<=materialize_limit:
        u=1-F(1,2**x);v=1-F(1,2**y)
        assert (1-v)**(2**a)==(1-u)**3/2
        result.update(real_input=u,real_output=v)
    return result

def adelic_walk(x,depth):
    """At each finite tick read x modulo 2^k,3^k; CRT gives common integer
    residue. Direct diagonal source supplied, not arbitrarily p-adic pair.
    """
    if type(x) is not int or x<0 or type(depth) is not int or depth<0:raise ValueError("natural source/depth")
    out=[]
    for k in range(depth+1):
        u=x%2**k;v=x%3**k;r=u+2**k*((v-u)*pow(2**k,-1,3**k)%3**k) if k else 0
        assert r==x%6**k
        out.append(dict(depth=k,clock=1-F(1,2**k),mark=nat_address((21,k)),
                        dyadic=u,ternary=v,crt=r,winding=x//6**k,modulus=6**k))
    return tuple(out)

def zeta_bracket(D,s,K):
    """Exact integral-test enclosure of the candidate endpoint Dirichlet sum
    for integer s>=2, K>=1. Analytic identity in manuscript uses Re(s)>1.
    """
    if type(s) is not int or s<2 or type(K) is not int or K<1:raise ValueError("paid sum and convergent exponent")
    a,L=D["terminal_base"],D["terminal_step"]
    partial=sum((F(1,(a+L*h)**s) for h in range(K)),F(0))
    tail=F(1,L*(s-1)*(a+L*K)**(s-1))
    return dict(base=a,step=L,s=s,K=K,partial=partial,lower=partial+tail,
                upper=partial+tail+F(1,(a+L*K)**s))


def refine_decode(D,new_reports,d,e):
    """Sharp information reduction from newly admitted already-marked reports.
    Same word, finer nested CRT cylinder. No fresh-factor assumption.
    """
    E=compile_history(D["letters"],D["reports"]+tuple(new_reports))
    L=E["origin_step"]//D["origin_step"]
    assert E["origin_step"]==L*D["origin_step"]
    shift=(E["origin_residue"]-D["origin_residue"])//D["origin_step"]
    assert E["origin_residue"]==D["origin_residue"]+D["origin_step"]*shift
    from math import gcd
    R=target(D,d,e)["rank"];S=target(E,d,e)["rank"]
    factor=gcd(R,L)
    assert R==S*factor and 0<=shift<L
    return dict(before_rank=R,after_rank=S,removed_rank=factor,index_shift=shift,index_stride=L,
                entropy_drop_log_argument=factor,refined=E)


def adelic_arrow(a,dyadic,ternary,k):
    """Actual branch on finite bipolar projection, exact precision shift.
    Inputs contain k+a bits and k trits; valuation a is separately paid.
    """
    if any(type(z) is not int for z in (a,dyadic,ternary,k)) or a<1 or k<0:
        raise ValueError("paid valuation and precision")
    if not 0<=dyadic<2**(k+a) or not 0<=ternary<3**k or (3*dyadic+1)%2**a:
        raise ValueError("incompatible branch chart")
    m=(3*dyadic+1)//2**a
    if k and m%2!=1:raise ValueError("valuation not exact")
    u=m%2**k;v=(3*ternary+1)*pow(2**a,-1,3**k)%3**k if k else 0
    r=u+2**k*((v-u)*pow(2**k,-1,3**k)%3**k) if k else 0
    return dict(depth=k,dyadic=u,ternary=v,crt=r,modulus=6**k,
                unwrapped_dyadic=m,dyadic_input=dyadic,ternary_input=ternary)


def zeno_adelic_step(x,depth):
    """Commuting real/adelic/integer step using explicit finite precision;
    output bound from known input, not inferred from residue stabilization.
    """
    a,y=odd_arrow(x);rows=[]
    for k in range(depth+1):
        v=adelic_arrow(a,x%2**(k+a),x%3**k,k)
        assert v["crt"]==y%6**k
        v["clock"]=1-F(1,2**k)
        v["bound_certified"]=6**k>(3*x+1)//2 # loose known-input bound
        if v["bound_certified"]:assert v["crt"]==y
        rows.append(v)
    return dict(real=zeno_step(x),input_walk=adelic_walk(x,depth),arrow_walk=tuple(rows))


def rail_cell(values):
    """Self-delimiting finite signed rail; length and all zig-zag payloads.
    Uses a binary prefix cell, not an oracle for digits of an unknown real.
    """
    from observational_succ.talisman_entanglement import zigzag
    values=tuple(values);acc=0;width=0
    for n in (len(values),*(zigzag(x) for x in values)):
        m=n+1;k=2*m.bit_length()-1
        acc=(acc<<k)|m;width+=k
    return dict(length=width,low=F(acc,2**width),high=F(acc+1,2**width),
                center=F(2*acc+1,2**(width+1)))

def decode_rail(z,*,max_fields=100000):
    from observational_succ.talisman_entanglement import unzigzag
    z=F(z)
    def read(t):
        n=decode_cell(t);k=gamma_cell(n)["length"];u=t*2**k
        return n,u-u.numerator//u.denominator
    n,z=read(z)
    if n>max_fields:raise ValueError("unpaid rail length")
    vals=[]
    for _ in range(n):
        v,z=read(z);vals.append(unzigzag(v))
    return tuple(vals)

def conditional_cohort(R,L,*,limit=100000):
    """Finite uniform reference auxiliary index and target: exact counting.
    Same information allocated differently; not an empirical trajectory."""
    from math import gcd,lcm
    from collections import Counter
    if any(type(v) is not int or v<1 for v in (R,L)):raise ValueError("positive ranks")
    G=gcd(R,L);N=lcm(R,L)
    if N>limit:raise ValueError("unpaid cohort support")
    rows=tuple((nat_address((22,R,L,h)),h,h%R,h%L) for h in range(N))
    joint=Counter((u,v) for _,_,u,v in rows)
    assert len(joint)==N and set(joint.values())=={1}
    assert all(sum((u,v) in joint for u in range(R))==R//G for v in range(L))
    return dict(target_rank=R,observation_rank=L,common_rank=G,conditional_rank=R//G,
                joint_rank=N,conditional_purity=F(G,R),rows=rows)


def decode_full_paid(C,B,deltas,anchor=None):
    """Blind exact history decoder with signed PP differences. Constant-word
    ambiguity is resolved by a paid zero difference or two consecutive exact
    differences (ratio 3/2^a); otherwise no unearned anchor."""
    pairs=tuple(deltas.items()) if isinstance(deltas,dict) else tuple(deltas)
    D=dict(pairs)
    if len(D)!=len(pairs):raise ValueError("duplicate exact transverse clock")
    if not D or any(type(i) is not int or i<0 or type(z) is not int for i,z in D.items()):
        raise ValueError("paid exact difference(s) required")
    g=gamma_word(C,B,anchor);mode="nonconstant Gamma"
    if g["letters"] is None:
        if 0 in D.values():a=2;mode="exact fixed-point difference"
        else:
            pair=next(((z,D[i+1]) for i,z in sorted(D.items()) if i+1 in D),None)
            if pair is None:return dict(status="unresolved constant clock",gamma=g,deltas=tuple(sorted(D.items())))
            q=F(3*pair[0],pair[1])
            if q.denominator!=1:raise ValueError("incompatible constant Gamma ratio")
            a=pow2log(q.numerator);mode="two exact constant-word differences"
        g=gamma_word(C,B,a)
    elif g["first"] is None:mode="separately paid anchor"
    i=min(D);res=exact_delta_origin(g["letters"],i,D[i])
    seq=[res["origin"]]
    for a in g["letters"]:
        b,y=odd_arrow(seq[-1])
        if b!=a:raise ValueError("decoded trajectory mismatch")
        seq.append(y)
    if any(i>=len(g["letters"]) or seq[i]-seq[i+1]!=z for i,z in D.items()):
        raise ValueError("inconsistent exact transverse tape")
    return dict(status="decoded",mode=mode,gamma=g,deltas=tuple(sorted(D.items())),
                origin=res["origin"],terminal=seq[-1],states=tuple(seq))



def next_clock(D):
    """From current paid fibre alone, certify next valuation or exact tail
    of possibilities. No future report or impulse in this query."""
    b,c=D["terminal_exponents"];y=D["terminal_base"]
    a=v2(3*y+1)
    return dict(known=a if a<b else None,dyadic_depth=b,
                unbounded_from=None if a<b else b)

def predict_next(D,d,e):
    G=next_clock(D)
    if G["known"] is None:return dict(clock=G,target=None,decoder=None)
    E=compile_history(D["letters"]+(G["known"],),D["reports"])
    assert E["origin_residue"]==D["origin_residue"] and E["origin_step"]==D["origin_step"]
    return dict(clock=G,target=target(E,d,e),decoder=E)
