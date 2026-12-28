"""Exact compulsory PI innovation on the existing PA/OM carrier.

Rank observables are NOT full source histories. Signed comparison arrows
are formal, while every marked actual replay is independently checked.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"principia_geometriae_pisotianae_adelicae"))
import pisot as pa
from observational_succ.marked_affine import Affine23
from observational_succ.ascensio_observers import gamma, masked_family, first_birth

H36=(-22,-3,-2,-1,0,0,-16,-15,-14,-13,-12,-11,-10,-9,-8,-7,-6,-5)*2
H9=(-8,0,0,-2,0,0,-5,-3,-1)
A13=Q(3,2)**34*Q(14,27)**21


@dataclass(frozen=True)
class Certificate:
    modulus:int
    root:int
    valuation_weight:int
    innovation_weight:int
    target:int
    potential:tuple

    def transition(self,r,a):
        if type(r) is not int or not 0<=r<self.modulus or type(a) is not int or a<1:
            raise ValueError("canonical residue and positive valuation required")
        s=(r+a+self.root-7)%self.modulus
        visible=int(s!=self.root*r%self.modulus)
        slack=(self.valuation_weight*a+self.innovation_weight*visible-self.target
               -self.potential[s]+self.potential[r])
        return s,visible,slack

    def verify(self):
        if len(self.potential)!=self.modulus or self.potential[0]!=min(self.potential):
            raise ValueError("bad potential or negative origin boundary")
        slacks=[self.transition(r,a)[2]
                for r in range(self.modulus) for a in range(1,self.modulus+1)]
        if min(slacks)<0:
            raise ValueError("negative reduced edge")
        return dict(edges=len(slacks),zero_edges=slacks.count(0),
                    min=min(slacks),max=max(slacks),
                    origin=self.potential[0],diameter=max(self.potential)-min(self.potential))


JOINT=Certificate(36,pa.integer_class(pa.BETA,2),1,18,13,H36)
TERNARY=Certificate(9,pa.root(3,2),2,9,8,H9)


def bellman(cert):
    """Independent exact shortest-path construction then all-edge check."""
    m=cert.modulus
    h=[0]*m
    edges=[]
    for r in range(m):
        for a in range(1,m+1):
            s=(r+a+cert.root-7)%m
            i=int(s!=cert.root*r%m)
            edges.append((r,s,cert.valuation_weight*a+cert.innovation_weight*i-cert.target))
    for _ in range(m-1):
        for r,s,c in edges:
            h[s]=min(h[s],h[r]+c)
    if any(h[s]>h[r]+c for r,s,c in edges):
        raise ValueError("negative cycle")
    return tuple(h)


def rank_receipt(word,cert):
    """Full residue tape plus unwrapped slacks; never a word decoder."""
    r=0;V=I=0;slacks=[];residues=[r];flags=[]
    for a in word:
        r,i,s=cert.transition(r,a)
        if s<0:
            raise ArithmeticError("potential failed")
        V+=a;I+=i;slacks.append(s);flags.append(i);residues.append(r)
    n=len(flags)
    margin=cert.valuation_weight*V+cert.innovation_weight*I-cert.target*n
    if margin!=sum(slacks)+cert.potential[r]-cert.potential[0] or margin<0:
        raise ArithmeticError("telescoping failed")
    return dict(n=n,V=V,I=I,margin=margin,residues=tuple(residues),
                flags=tuple(flags),slacks=tuple(slacks),E=55*n-34*V)


@dataclass(frozen=True)
class Defect:
    """Formal sigma(prefix)^-1 followed by actual next prefix."""
    mark: Affine23
    numerator: int
    scale: int
    rank: pa.ZBeta


def defect(prefix,sigma_prefix,next_mark):
    """Keep full affine signed carry plus predetermined integral clearing."""
    d=sigma_prefix.inverse().then(next_mark)
    # d.C = (C_next - 3^d.n C_sigma)/2^sigma.V.
    scale=2**sigma_prefix.V*3**max(0,-d.n)
    q=d.C*scale
    if q.denominator!=1:
        raise ArithmeticError("missing denominator clearance")
    w=pa.rank_element(d.V,d.n)
    if w!=pa.rank_element(next_mark.V,next_mark.n)-pa.BETA*pa.rank_element(prefix.V,prefix.n):
        raise ArithmeticError("rank projection did not commute")
    if sigma_prefix.then(d)!=next_mark:
        raise ArithmeticError("signed defect arrow did not reconstruct")
    return Defect(d,int(q),scale,w)


def decode_defects(tape):
    """Exact inverse on the image; reject malformed signed rows."""
    prefix=Affine23();word=()
    for item in tape:
        sigma=pa.sigma_mark(word)
        next_mark=sigma.then(item.mark)
        if next_mark.n!=len(word)+1 or next_mark.C.denominator!=1:
            raise ValueError("not one more positive word")
        longer=pa.decode(next_mark.n,next_mark.V,int(next_mark.C))
        if longer[:-1]!=word or Affine23.word(longer)!=next_mark:
            raise ValueError("wrong prefix or carry")
        if defect(prefix,sigma,next_mark)!=item:
            raise ValueError("defect metadata/carry mismatch")
        word=longer;prefix=next_mark
    return word,prefix


def compile_word(word):
    """Free positive word, chronological Gamma & full signed innovation tape."""
    word=tuple(word)
    if any(type(a) is not int or a<1 for a in word):
        raise ValueError("positive valuation required")
    prefix=Affine23();s=Affine23()
    tape=[];ranks=[pa.ZBeta()];impulses=[0];carries=[0]
    for a in word:
        impulses.append(2**prefix.V)
        nxt=prefix.then(Affine23.word((a,)))
        tape.append(defect(prefix,s,nxt))
        prefix=nxt;s=s.then(pa.sigma_mark((a,)))
        ranks.append(pa.rank_element(prefix.V,prefix.n))
        carries.append(int(prefix.C))
    if gamma(tuple(impulses),1,3)!=tuple(carries) or gamma(tuple(carries),-1,3)!=tuple(impulses):
        raise ArithmeticError("native raw Gamma failure")
    ua=(0,)+tuple(a-7 for a in word);ub=(0,)+(1,)*len(word)
    aa=gamma(ua,1,1);bb=gamma(ub,1,1)
    if tuple((z.a,z.b) for z in ranks)!=tuple(zip(aa,bb)):
        raise ArithmeticError("native rank Gamma failure")
    if gamma(aa,-1,1)!=ua or gamma(bb,-1,1)!=ub:
        raise ArithmeticError("native rank inverse failed")
    # Matrix-coefficient finite resolvent, kept distinct from scalar Gamma.
    z=pa.ZBeta()
    for item,w in zip(tape,ranks[1:]):
        z=pa.BETA*z+item.rank
        if z!=w:
            raise ArithmeticError("Pisot inverse failed")
    if decode_defects(tape)!=(word,prefix):
        raise ArithmeticError("full defect decode failure")
    rj,rt=rank_receipt(word,JOINT),rank_receipt(word,TERNARY)
    for i,item in enumerate(tape):
        if rj["flags"][i]!=int(any(pa.ports(item.rank,2,2))):
            raise ArithmeticError("joint rank flag disagrees with exact ports")
        if rt["flags"][i]!=int(pa.ports(item.rank,0,2)[1]!=0):
            raise ArithmeticError("ternary flag disagrees with exact port")
    E=rj["E"];n=len(word)
    if 612*rj["I"]<387*n+E or 153*rt["I"]<81*n+E:
        raise ArithmeticError("Fibonacci debt coupling failed")
    return dict(word=word,mark=prefix,tape=tuple(tape),ranks=tuple(ranks),
                carry_gamma=tuple(carries),impulses=tuple(impulses),
                joint=rj,ternary=rt,E=E)


def literal_word(x,n):
    if type(x) is not int or x<=0 or x%2!=1 or type(n) is not int or n<0:
        raise ValueError("positive odd source and nonnegative time")
    y=x;w=[]
    for _ in range(n):
        a=pa.v2(3*y+1);y=(3*y+1)//2**a;w.append(a)
    return tuple(w)


def actual(x,word,source_id="PI",epoch=0):
    """Source-marked independent OM replay (including all root repetitions)."""
    word=tuple(word)
    rec=pa.actual(x,word,source_id,epoch)
    out=compile_word(word)
    if out["mark"]!=Affine23(rec["n"],rec["V"],rec["C"]) or rec["gamma"]!=out["carry_gamma"]:
        raise ArithmeticError("source and signed defect receipts differ")
    out["source"]=rec
    return out


def paid_flags(out,epoch,depth=2):
    """Only declared integer masks at the selected TL epoch; no binary claims."""
    if type(depth) is not int or depth<1:
        raise ValueError("positive ternary depth")
    lanes={}
    for i,d in enumerate(out["tape"]):
        lanes[(i,"a")]=d.rank.a
        lanes[(i,"b")]=d.rank.b
        lanes[(i,"cleared carry")]=d.numerator
    if not lanes:
        raise ValueError("nonempty innovation tape required")
    family=masked_family(epoch,((3,depth),),lanes)
    m=3**depth;root=pa.root(3,depth);decoded={}
    for ((key,operand),(turn,)) in family.rows:
        if operand!=lanes[key] or (m*turn).denominator!=1:
            raise ArithmeticError("Talisman mask mismatch")
        decoded[key]=int(m*turn)
    ports=[]
    for i,d in enumerate(out["tape"]):
        r=(decoded[(i,"a")]+root*decoded[(i,"b")])%m
        if r!=pa.ports(d.rank,0,depth)[1] or decoded[(i,"cleared carry")]!=d.numerator%m:
            raise ArithmeticError("paid selected port or numerator mismatch")
        ports.append(r)
    flags=tuple(int(r!=0) for r in ports)
    if depth==2 and flags!=out["ternary"]["flags"]:
        raise ArithmeticError("paid ternary innovation flag mismatch")
    return dict(epoch=epoch,depth=depth,ports=tuple(ports),flags=flags,
                cleared_carry=tuple(decoded[(i,"cleared carry")] for i in range(len(ports))))


def floor_debt(out):
    """Exact FR floor-13 cone, no descent along the selected source."""
    states=out["source"]["states"];x=states[0];n=out["mark"].n;V=out["mark"].V
    if x<13 or min(states)<x:
        raise ValueError("requires source >=13 and no descent")
    factor=Q(3,2)**n*Q(14,27)**(V-n)
    E=out["E"]
    if Q(states[-1]+1,x+1)>factor or factor<1:
        raise ArithmeticError("native shortened floor factor failed")
    if not (A13<Q(1) and A13**101<Q(14,27) and A13**100>=Q(14,27)):
        raise ArithmeticError("bad exact debt certificate")
    if 101*E<=n:
        raise ArithmeticError("Fibonacci debt lower failed")
    return dict(n=n,V=V,E=E,I=out["joint"]["I"],I3=out["ternary"]["I"],
                strict_debt_margin=101*E-n)


def injective_budget(out):
    """No descent, pairwise distinct departure states, x>=5.
    Returns exact integer bound and rejects a repeated-root/cycle claim.
    """
    states=out["source"]["states"];x=states[0];n=out["mark"].n;V=out["mark"].V
    if x<5 or min(states)<x or len(set(states[:-1]))!=n:
        raise ValueError("requires distinct departures >= fixed source >=5")
    product=Q(1)
    for y in states[:-1]:
        product*=Q(3*y+1,3*y)
    if product!=Q(2**V*states[-1],3**n*x):
        raise ArithmeticError("exact altitude product failed")
    if product**5>Q(x+2*n,x):
        raise ArithmeticError("distinct occupation bound failed")
    I=out["joint"]["I"];J=out["ternary"]["I"]
    # Compare exact rational powers even when rank lower bound is negative.
    # V >= 13n-18I by the telescoped certificate.
    hi=Q(3)**(5*n)*Q(x+2*n,x)
    if Q(2)**(5*V)>hi or Q(2)**(5*(13*n-18*I))>hi:
        raise ArithmeticError("joint coercive budget failed")
    # 2V >= 8n-9J. Square the prior bound to avoid half exponents.
    if Q(2)**(5*(8*n-9*J))>hi**2:
        raise ArithmeticError("ternary coercive budget failed")
    return dict(n=n,V=V,I=I,I3=J,occupation_upper=str(Q(x+2*n,x)))


def silence_letter(depth):
    """Least positive a for (a-7)+beta =0 mod beta^depth."""
    if type(depth) is not int or depth<1:
        raise ValueError("positive beta depth")
    m=6**depth
    a=(7-pa.integer_class(pa.BETA,depth))%m or m
    if any(pa.ports(pa.ZBeta(a-7,1),depth,depth)):
        raise ArithmeticError("wrong selected silence class")
    return a


def quiet_runs(out,depth):
    """Exact quiet-run altitude prices, not an assumption of fixed entry height."""
    A=silence_letter(depth);tape=out["tape"]
    runs=[];j=0
    while j<len(tape):
        if any(pa.ports(tape[j].rank,depth,depth)):
            j+=1;continue
        k=j
        while k<len(tape) and not any(pa.ports(tape[k].rank,depth,depth)):
            k+=1
        if any(a<A or (a-A)%6**depth for a in out["word"][j+depth:k]):
            raise ArithmeticError("quiet suffix failed compulsory letter class")
        ell=k-j
        power=(A-2)*max(0,ell-depth)-min(ell,depth)
        if "source" in out and Q(out["source"]["states"][j])<Q(2)**power:
            raise ArithmeticError("entry altitude violated")
        runs.append((j,k,A,power));j=k
    return tuple(runs)


def norm_budget(out):
    """Pointwise no-descent norm coercivity and finite paid depth requests.

    No claim that the rank norm is a physical energy or an upper budget
    on actual orbits. The returned depths are sufficient, not minimal.
    """
    states=out["source"]["states"];x=states[0]
    if min(states)<x:
        raise ValueError("requires no descent from original positive source")
    V=0
    rows=[]
    for i,(a,d) in enumerate(zip(out["word"],out["tape"])):
        P=V;V+=a
        # product of 3 + 1/state <= 4 at each completed turn.
        if not i<=P<=2*i or not i+1<=V<=2*(i+1):
            raise ArithmeticError("no-descent rank envelope violated")
        v,n=d.mark.V,d.mark.n
        N=d.rank.norm()
        if N!=v*v-7*v*n-6*n*n or not N:
            raise ArithmeticError("zero or malformed rank innovation")
        B=456*max(1,i)**2
        if i>=1 and not (11*i-2<=-v<=18*i and 1-i<=n<=1 and
                         (11*i-3)*(3*i+6)<=N<=B):
            raise ArithmeticError("quadratic norm coercivity failed")
        if abs(N)>B:
            raise ArithmeticError("norm upper envelope failed")
        k6=1
        while 6**k6<=B:
            k6+=1
        k2=1
        while 2**k2<=B:
            k2+=1
        k3=1
        while 3**k3<=B:
            k3+=1
        r6=pa.ports(d.rank,k6,k6)
        r2,r3=pa.ports(d.rank,k2,k3)
        if not any(r6) or not r2 or not r3:
            raise ArithmeticError("norm-certified depth failed")
        t=first_birth(3,k3)
        if 4*t>9*B+7:
            raise ArithmeticError("birth-epoch envelope failed")
        rows.append(dict(i=i,norm=N,bound=B,joint_depth=k6,binary_depth=k2,ternary_depth=k3,binary_residue=r2,
                         ternary_epoch=t,ternary_residue=r3))
    return tuple(rows)


def mask_single(out,index,depth,epoch):
    """Paid single innovation's signed coefficient & cleared-numerator mask."""
    if not 0<=index<len(out["tape"]) or depth<1:
        raise ValueError("invalid single mask")
    d=out["tape"][index]
    lanes={"a":d.rank.a,"b":d.rank.b,"cleared carry":d.numerator}
    fam=masked_family(epoch,((3,depth),),lanes)
    m=3**depth;res={}
    for ((key,operand),(turn,)) in fam.rows:
        if operand!=lanes[key] or (m*turn).denominator!=1:
            raise ArithmeticError("mask mismatch")
        res[key]=int(m*turn)
    r=(res["a"]+pa.root(3,depth)*res["b"])%m
    if r!=pa.ports(d.rank,0,depth)[1] or res["cleared carry"]!=d.numerator%m:
        raise ArithmeticError("single mask not exact")
    return dict(index=index,depth=depth,epoch=epoch,rank_residue=r,
                cleared_carry=res["cleared carry"])


def sharp_family(high,v):
    """Legal moving-source no-descent family nearing the exact slope boundary.
    high=13 for joint certificate, high=4 for ternary certificate.
    No fixed source supplied or asserted.
    """
    if high not in (4,13) or type(v) is not int or v<1:
        raise ValueError("positive high-block length and declared high label")
    def rises(u):
        return 3**(3*u+v)>=2**(3*u+high*v)
    lo,hi=0,1
    while not rises(hi):
        hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if rises(mid):hi=mid
        else:lo=mid
    u=hi;word=(1,)*(3*u)+(high,)*v
    if not rises(u) or rises(u-1):
        raise ArithmeticError("minimal growth rail failed")
    x=pa.source_cylinder(word)
    r=pa.actual(x,word,"moving sharp family")
    if min(r["states"])<x or len(set(r["states"][:-1]))!=len(word):
        raise ArithmeticError("no-descent or departure distinctness failed")
    cert=JOINT if high==13 else TERNARY
    rr=rank_receipt(word,cert)
    if rr["margin"] or rr["I"]!=2*u or rr["residues"][-1]:
        raise ArithmeticError("sharp cycle concatenation failed")
    if pa.v2(x+1)<3*u+1:
        raise ArithmeticError("source rail price failed")
    return dict(high=high,v=v,u=u,n=rr["n"],V=rr["V"],I=rr["I"],E=rr["E"],
                source=x,terminal=r["states"][-1],word=word)
