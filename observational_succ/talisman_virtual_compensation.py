"""Signed two-bit virtual-pole compensation with all microclock carry.

Static parity prefix from CT's universal dyadic table; no forward orbit
input. Adjacent neutral cancellation is exact, including the boundary
debit. Root, renewal, and real/adic place closure are distinguished.
"""
from fractions import Fraction as F
from observational_succ.talisman_ternary_intertextion import address
from observational_succ.talisman_ternary_convergence import carrier_prefix, virtual_ledger, split


def decode_signs(initial, signs):
    """Inverse of s_l=b_l+b_(l+1)-1 with an explicit initial pole."""
    if type(initial) is not int or initial not in (0,1):
        raise ValueError("binary initial pole")
    bits=[initial]
    for s in signs:
        if type(s) is not int or s not in (-1,0,1):
            raise ValueError("signed alphabet")
        b=1+s-bits[-1]
        if b not in (0,1):raise ValueError("incompatible pole transition")
        bits.append(b)
    return tuple(bits)


def micro_ledger(x,L,width=8):
    """L signed edges use L+1 parity bits, including the boundary bit.

    x may be even for a local renewal chart; odd x is the primal J*0 rail.
    R=q*floor((y-1)/2) is integer-rank weighted at every microclock.
    """
    if type(x) is not int or x<1 or type(L) is not int or L<0:
        raise ValueError("positive origin, nonnegative horizon")
    T=carrier_prefix(x,L+1,width)
    E=set(T["positions"]);bits=tuple(int(i in E) for i in range(L+1))
    signs=tuple(a+b-1 for a,b in zip(bits,bits[1:]))
    assert decode_signs(bits[0],signs)==bits
    P=H=1;C=0;m=0;G=D=U=V=N=F(0);z=(x-1)//2
    B0=F(1-bits[0],2);states=[];rows=[]
    for i,b in enumerate(bits):
        y,rem=divmod(H*x+C,P)
        assert rem==0 and y>0 and y%2==b and P==2**i
        q=F(P,H);W=q*y;r=(y-1)//2;R=q*r;B=F(1-b,2)*q
        shifted_D=D+B-B0
        assert shifted_D>=0
        assert W==x+G and q==1-G+2*D
        assert G==U+N and shifted_D==V+N
        assert R==z+G-shifted_D==z+U-V
        assert R==(W-q)/2-B
        states.append(dict(mark=address((60,x,i)),micro=i,bit=b,value=y,rank=r,
                          gamma=(P,H,C),q=q,W=W,R=R,boundary_debit=B,
                          raw_activation=G,raw_discharge=D,shifted_discharge=shifted_D,
                          positive=U,negative=V,neutral=N))
        if i==L:break
        nxt=bits[i+1];s=signs[i]
        P1=2*P;H1=H*3**b;C1=3**b*C+P*b;q1=F(P1,H1)
        omega=q1/2
        g=F(b,3)*q;d=F(1-b,2)*q;d1=(1-nxt)*omega
        pos=max(s,0)*omega;neg=max(-s,0)*omega;common=b*(1-nxt)*omega
        assert g==pos+common and d1==neg+common and g-d1==s*omega
        assert q1-q==-g+2*d
        assert s==b+nxt-1
        # omega exactly 2^i / 3^(number of odds through i).
        assert omega==F(2**i,H1)
        rows.append(dict(mark=address((61,x,i)),micro=i,poles=(b,nxt),signal=s,
                         omega=omega,signed=s*omega,raw_activation=g,raw_discharge=d,
                         paired_discharge=d1,positive=pos,negative=neg,neutral=common,
                         gamma_before=(P,H,C),gamma_after=(P1,H1,C1),
                         v2=i if s else None,v3=-(m+b) if s else None,
                         ternary_exponent=m+b))
        m+=b
        G+=g;D+=d;U+=pos;V+=neg;N+=common
        P,H,C=P1,H1,C1
    for i,row in enumerate(rows):
        a,b=states[i:i+2]
        assert b["R"]-a["R"]==row["signed"]
        assert row["signal"]==(2*a["bit"]-1)*(a["rank"]%2)
        assert 2*b["rank"]==3**a["bit"]*a["rank"]+row["signal"]
        assert b["bit"]==1+row["signal"]-a["bit"]
        assert b["W"]-a["W"]==row["raw_activation"]
    # Exact prefix-residual join with the last observed parity bit.
    b=bits[-1];s=states[-1];P,H,C=s["gamma"]
    assert T["gamma"]==(2*P,3**b*H,3**b*C+P*b)
    return dict(origin=x,horizon=L,source_rank=z,initial_pole=bits[0],bits=bits,signs=signs,
                carrier=T,states=tuple(states),rows=tuple(rows),
                first_root_pair=next((s["micro"] for s in states if s["rank"]==0),None))


def macro_compensation(x,n,width=8,forms=True):
    """Match every signed microedge to existing accelerated Gamma row."""
    T=virtual_ledger(x,n,width,forms);L=T["states"][-1]["micro"]
    U=micro_ledger(x,L,width);blocks=[]
    for i,row in enumerate(T["rows"]):
        a,b=T["states"][i:i+2];lo=a["micro"];hi=b["micro"];k=row["a"]
        m=U["rows"][lo:hi];s=U["states"][lo];t=U["states"][hi]
        assert s["bit"]==t["bit"]==1 and hi-lo==k
        assert s["gamma"]==a["gamma"] and t["gamma"]==b["gamma"]
        assert s["R"]==a["B"]/2 and t["R"]==b["B"]/2
        p=sum((r["positive"] for r in m),F(0))
        d=sum((r["negative"] for r in m),F(0))
        c=sum((r["neutral"] for r in m),F(0))
        g=sum((r["raw_activation"] for r in m),F(0))
        v=sum((r["paired_discharge"] for r in m),F(0))
        assert g==row["pressure"]==p+c and v==g*(2**(k-1)-1)==d+c
        assert p-d==row["rank_delta"]
        assert 2*v-g==t["q"]-s["q"]
        blocks.append(dict(mark=row["mark"],clock=i,span=(lo,hi),a=k,
                           source=a["x"],target=b["x"],raw_activation=g,raw_discharge=v,
                           positive=p,negative=d,neutral=c,net=p-d,words=tuple(r["signal"] for r in m),
                           primitive=row["pair_max"],Y=row["Y"],source_purchase=row["source_purchase"],
                           rank_residuals=(s["R"],t["R"]),gamma=(a["gamma"],b["gamma"]),
                           cofactor_rails=row["rails"],adelic_residuals=(a["residuals"],b["residuals"])))
    # Admittance on the final endpoint uses one explicit static next edge.
    last=T["states"][-1]["x"]
    lookahead=virtual_ledger(last,1,width,False)["rows"][0]
    Y=tuple(row["Y"] for row in T["rows"])+(lookahead["Y"],)
    R=tuple(st["B"]/2 for st in T["states"])
    energy=tuple(y*r for y,r in zip(Y,R))
    for i,row in enumerate(blocks):
        p=Y[i]*row["positive"];d=Y[i]*row["negative"]
        transport=R[i+1]*(Y[i+1]-Y[i])
        assert energy[i+1]-energy[i]==p-d+transport
        row.update(weighted_positive=p,weighted_negative=d,weighted_neutral=Y[i]*row["neutral"],
                   admittance_pair=(Y[i],Y[i+1]),energy_pair=(energy[i],energy[i+1]),
                   primitive_transport=transport)
    wp=sum((r["weighted_positive"] for r in blocks),F(0))
    wd=sum((r["weighted_negative"] for r in blocks),F(0))
    tr=sum((r["primitive_transport"] for r in blocks),F(0))
    assert energy[-1]-energy[0]==wp-wd+tr
    s=U["states"][-1];G=s["raw_activation"];D=s["raw_discharge"];Q=s["q"]
    assert 2*D==G+Q-1 and s["R"]==F(x-1,2)+G-D
    return dict(origin=x,n=n,macro=T,micro=U,blocks=tuple(blocks),
                activation=G,discharge=D,neutral=s["neutral"],positive=s["positive"],negative=s["negative"],
                residual=s["R"],first_root=T["first_root"],
                weighted=dict(initial=energy[0],final=energy[-1],positive=wp,negative=wd,transport=tr,
                              admittance=Y,residuals=R,energy=energy,lookahead=lookahead))


def renewal(x,width=8):
    """First nonneutral event from the current rank, not a stopping hint."""
    if type(x) is not int or x<1:raise ValueError("positive integer")
    r=(x-1)//2;b=x%2
    if r==0:
        T=micro_ledger(x,4,width)
        assert not any(T["signs"])
        return dict(origin=x,rank=r,kind="ROOT_PAIR",offset=None,sign=0,weight=F(0),ledger=T)
    h=(r&-r).bit_length()-1
    sign=(2*b-1)*(-1)**h
    T=micro_ledger(x,h+1,width)
    assert T["signs"]==(0,)*h+(sign,)
    row=T["rows"][-1];w=row["omega"]
    out=dict(origin=x,rank=r,kind="EMISSION",offset=h,sign=sign,weight=w,
             relative=w/r,ledger=T)
    if b:
        k=h//2;e=h%2
        a,d,u=split(r);assert a==h
        assert w==F(2**e,3)*F(4,3)**k and w/r==F(1,3**(k+1+d)*u)
        v=virtual_ledger(x,1,width,False)["rows"][0];M=v["pair_max"];Y=v["Y"]
        assert h<=(4*M).bit_length()-1
        assert w>=F(x,27)*Y and w/r>=Y/12
        out.update(primitive=M,Y=Y,primitive_rank=u,ternary_depth=d,neutral_pairs=k,
                   primitive_horizon=(4*M).bit_length()-1,relative_floor=Y/12,
                   absolute_floor=F(x,27)*Y,first_edge=v)
    return out


def pole_run(x,width=8):
    """Exact consecutive nonneutral run at the current orientation.

    Remaining rank is (3**b)**k * odd_part(r+1) - 1.
    A zero count means the next edge is neutral.
    """
    if type(x) is not int or x<1:raise ValueError("positive integer")
    r=(x-1)//2;b=x%2
    if not r:
        return dict(origin=x,rank=r,pole=b,length=0,terminal=True,endpoint_rank=0,
                    ledger=micro_ledger(x,1,width))
    k=((r+1)&-(r+1)).bit_length()-1
    u=(r+1)//2**k
    T=micro_ledger(x,k+1,width)
    assert T["signs"]==(2*b-1,)*k+(0,)
    e=T["states"][k]
    assert e["bit"]==b and e["rank"]==3**(b*k)*u-1
    assert T["states"][k+1]["bit"]==1-b
    return dict(origin=x,rank=r,pole=b,length=k,odd_part=u,endpoint_rank=e["rank"],
                terminal=e["rank"]==0,ledger=T)


def compensation_pair(x,width=8):
    """Positive burst, neutral switch, negative burst, neutral return.

    Exact charge balance and mantissa class; no claim that every pair
    compensates. k=0 and l=0 are legitimate empty bursts.
    """
    if type(x) is not int or x<1 or x%2==0:raise ValueError("positive odd origin")
    r=(x-1)//2;k=((r+1)&-(r+1)).bit_length()-1;u=(r+1)//2**k
    v=3**(k+1)*u-1;l=(v&-v).bit_length()-2
    assert l>=0
    T=micro_ledger(x,k+l+2,width)
    assert T["signs"]==(1,)*k+(0,)+(-1,)*l+(0,)
    G=1-F(2,3)**k;D=F(2,3)**(k+1)*(2**l-1)
    assert T["states"][-1]["positive"]==G and T["states"][-1]["negative"]==D
    assert T["states"][-1]["R"]==r+G-D
    threshold=0
    while 2**(k+threshold+1)+2**k<3**(k+1):threshold+=1
    modulus=2**(threshold+1);residue=pow(3**(k+1),-1,modulus)
    assert (D>=G)==(l>=threshold)==(u%modulus==residue)
    return dict(origin=x,rank=r,positive_run=k,negative_run=l,mantissa=u,
                activation=G,discharge=D,net=G-D,compensates=D>=G,
                threshold=threshold,modulus=modulus,residue=residue,
                mantissa_fraction=F(1,2**threshold),ledger=T)
