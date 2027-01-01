"""Fixed-origin mantissa return, exact signed compensation and cylinders.

The positive-pole section x=2**h*u-1 uses h>=1,u positive odd.
Return labels are (h,g,h_next), g=v2(3**h*u-1).
Construction is direct arithmetic, and independent static microledgers
can verify the full word; no forward orbit is supplied.
"""
from fractions import Fraction as F
from observational_succ.talisman_virtual_compensation import (
    compensation_pair, micro_ledger,
)
from observational_succ.talisman_ternary_convergence import virtual_ledger, split
from observational_succ.talisman_ternary_intertextion import address, ternary_form


def vp(n,p=2):
    if type(n) is not int or not n or p<2:raise ValueError("nonzero integer")
    n=abs(n);v=0
    while n%p==0:n//=p;v+=1
    return v


def chart(x):
    if type(x) is not int or x<1 or x%2==0:raise ValueError("positive odd source")
    h=vp(x+1);u=(x+1)//2**h
    return h,u


def threshold(h):
    """Least g=ell+1 giving nonpositive signed real return drive."""
    if type(h) is not int or h<1:raise ValueError("positive depth")
    g=1
    while 2**(h+g)+2**h<2*3**h:g+=1
    return g


def transition(h,g,j):
    if any(type(a) is not int or a<1 for a in (h,g,j)):
        raise ValueError("positive return labels")
    P=2**(g+j);H=3**h;C=2**g-1
    # Next odd mantissa, not just integrality, is the endpoint condition.
    r=(P-C)*pow(H,-1,2*P)%(2*P)
    v=(H*r+C)//P
    assert P*v==H*r+C and 1<=v<2*H and v%2==1
    theta=F(2**(h+g),H)
    pos=1-F(2,3)**(h-1)
    neg=F(2,3)**h*(2**(g-1)-1)
    net=pos-neg
    assert net==1-theta/2-F(2,3)**(h-1)/3
    assert (net<=0)==(g>=threshold(h))
    return dict(h=h,g=g,next_h=j,P=P,H=H,C=C,residue=r,modulus=2*P,
                target_residue=v,target_modulus=2*H,theta=theta,activation=pos,discharge=neg,net=net,
                threshold=threshold(h),compensates=net<=0,
                odd_fraction=F(1,2**(g+j)))


def cofactor_carry(h,g,u):
    """Exact ternary interaction in H*u + (2**g-1)."""
    a=h+vp(u,3);b=vp(2**g-1,3);m=min(a,b)
    v=3**h*u+2**g-1
    left=3**h*u//3**m;right=(2**g-1)//3**m
    extra=vp(left+right,3)
    assert vp(v,3)==m+extra
    if a!=b:assert extra==0
    assert b==(0 if g%2 else 1+vp(g,3))
    if m:
        assert g%(2*3**(min(h,m)-1))==0
    return dict(left_depth=a,right_depth=b,common_depth=m,normalized_left=left,
                normalized_right=right,extra=extra,endpoint_depth=m+extra)


def return_step(x,verify=True,width=8):
    h,u=chart(x)
    V=3**h*u-1;g=vp(V);y=V//2**g;j,w=chart(y)
    t=transition(h,g,j);P,H,C=t["P"],t["H"],t["C"]
    assert P*w==H*u+C and u%t["modulus"]==t["residue"]
    q=(u-t["residue"])//(2*P)
    assert w==t["target_residue"]+2*H*q
    assert y==2**j*w-1
    assert F(w,u)>F(2**h,2**j)/t["theta"]
    if t["net"]>0 and j<h:assert w>u
    t.update(origin=x,target=y,mantissa=u,next_mantissa=w,
             mantissa_ratio=F(w,u),depth_ratio=F(2**j,2**h),
             lift=(u-t["residue"])//t["modulus"],
             ternary_carry=cofactor_carry(h,g,u),
             # Original Gamma in the x=2^h*u-1 chart.
             original_gamma=(2**(h+g),H,H-2**h),
             source_primitive=split(u),target_primitive=split(w),
             source_rank=(x-1)//2,target_rank=(y-1)//2)
    d=t["ternary_carry"]["endpoint_depth"]
    if d:
        s=min(h,d);required=2*3**(s-1)
        assert g%required==0
        if required>=t["threshold"]:assert t["compensates"]
    else:required=1
    t["ternary_depth_forced_g"]=required
    # On a failed return the transport term cannot resonate at the old
    # ternary depth. New ternary depth is exactly the depth of 2**g-1.
    if not t["compensates"]:
        assert g<threshold(h)<=h and d==(0 if g%2 else 1+vp(g,3))<h
        assert t["target_primitive"][2]*3**d==w
        if g%2:assert t["target_primitive"][2]==w
        else:assert F(t["target_primitive"][2])>=F(2*w,3*g)
    if t["compensates"]:
        assert t["theta"]>=F(4,3)
        assert F(y-1,2)<=F(3,4)*F(x-1,2)
    # 2^(h+g)y=H*x +H-2^h, exactly.
    p,H0,c=t["original_gamma"]
    assert p*y==H0*x+c
    if verify:
        cv=compensation_pair(x,width)
        assert cv["ledger"]["states"][-1]["value"]==y
        assert (cv["positive_run"]+1,cv["negative_run"]+1)==(h,g)
        assert (cv["activation"],cv["discharge"],cv["net"])==(t["activation"],t["discharge"],t["net"])
        assert cv["ledger"]["states"][-1]["gamma"]==(p,H0,c)
        t["micro_ledger"]=cv["ledger"]
        macro=virtual_ledger(x,h,width,False)
        assert macro["word"]==(1,)*(h-1)+(g+1,)
        assert macro["states"][-1]["gamma"]==(p,H0,c)
        t["macro_ledger"]=macro
        M=macro["rows"][0]["pair_max"]
        assert h<=(8*M+2).bit_length()-1
        t["primitive_h_bound"]=(8*M+2).bit_length()-1
        t["initial_pair_max"]=M
        t["initial_Y"]=F(1,M)
    return t


def compose(labels):
    """Complete mantissa prefix cylinder. Labels are coherent triples."""
    labels=tuple(tuple(a) for a in labels)
    P=H=1;C=0;rows=[]
    for i,(h,g,j) in enumerate(labels):
        if i and labels[i-1][2]!=h:raise ValueError("incoherent chart junction")
        t=transition(h,g,j)
        C=t["H"]*C+P*t["C"];P*=t["P"];H*=t["H"]
        r=(P-C)*pow(H,-1,2*P)%(2*P)
        v=(H*r+C)//P
        assert P*v==H*r+C and 1<=v<2*H and v%2==1
        rows.append(dict(P=P,H=H,C=C,residue=r,modulus=2*P,
                         target_residue=v,target_modulus=2*H))
    r=(P-C)*pow(H,-1,2*P)%(2*P);v=(H*r+C)//P
    return dict(labels=labels,P=P,H=H,C=C,residue=r,target_residue=v,target_modulus=2*H,
                modulus=2*P,prefixes=tuple(rows),odd_fraction=F(1,P))


def realize(labels,lift=0,verify=True):
    """Construct a positive origin for an arbitrary finite coherent chart word."""
    if type(lift) is not int or lift<0:raise ValueError("nonnegative source lift")
    t=compose(labels)
    if not t["labels"]:raise ValueError("nonempty return word")
    u=t["residue"]+t["modulus"]*lift;h=t["labels"][0][0]
    x=2**h*u-1;y=x;out=[]
    for label in t["labels"]:
        r=return_step(y,verify)
        assert (r["h"],r["g"],r["next_h"])==label
        out.append(r);y=r["target"]
    assert t["P"]*out[-1]["next_mantissa"]==t["H"]*u+t["C"]
    return dict(origin=x,source_mantissa=u,lift=lift,target=y,cylinder=t,rows=tuple(out))


def mantissa_tape(x,n,width=8,verify=True):
    """Fixed source, prescribed return count (not stopping time)."""
    if type(n) is not int or n<0:raise ValueError("nonnegative return count")
    h0,u0=chart(x);u=u0;h=h0;y=x;Q=F(1);J=F(1);G=D=F(0)
    P=H=1;C=0;m=0;p0=H0=1;c0=0;last_r=1
    rows=[];states=[]
    for i in range(n+1):
        R=Q*F(y-1,2);B=J*u
        assert J==Q*F(2**h,2**h0)
        assert R==2**(h0-1)*B-Q==F(x-1,2)+G-D
        assert P*u==H*u0+C and p0*y==H0*x+c0
        mu=(P-C)*pow(H,-1,2*P)%(2*P);lift=(u0-mu)//(2*P)
        nu=(H*mu+C)//P
        assert P*nu==H*mu+C and 1<=nu<2*H and nu%2==1
        assert u0==mu+2*P*lift and u==nu+2*H*lift and mu>=last_r
        aperture=ternary_form((u-1)//2,depth=m)
        assert aperture["atom"]["value"]==int(lift==0)
        states.append(dict(mark=address((62,x,i)),index=i,x=y,h=h,u=u,Q=Q,J=J,
                           rank=F(y-1,2),weighted_rank=R,weighted_mantissa=B,
                           activation=G,discharge=D,gamma=(P,H,C),original_gamma=(p0,H0,c0),
                           source_residue=mu,source_modulus=2*P,source_lift=lift,
                           target_residue=nu,target_modulus=2*H,ternary_depth=m,
                           target_aperture=aperture,source_purchase=mu-last_r))
        last_r=mu
        if i==n:break
        t=return_step(y,verify,width);j=t["next_h"]
        p,H1,c=t["P"],t["H"],t["C"]
        Q1=Q*t["theta"];J1=J*F(p,H1)
        rel=J*F(c,H1);dQ=Q1-Q
        assert J1*t["next_mantissa"]-B==rel>0
        net=Q*t["net"]
        assert net==2**(h0-1)*rel-dQ
        G+=Q*t["activation"];D+=Q*t["discharge"]
        rows.append(dict(mark=states[-1]["mark"],index=i,transport=t,scale=(Q,Q1),
                         mantle_scale=(J,J1),weighted_mantissa_carry=rel,
                         scale_delta=dQ,weighted_net=net,
                         weighted_activation=Q*t["activation"],weighted_discharge=Q*t["discharge"]))
        C=H1*C+P*c;P*=p;H*=H1;m+=h
        a,b,c=t["original_gamma"];c0=b*c0+p0*c;p0*=a;H0*=b
        y,u,h=t["target"],t["next_mantissa"],j;Q,J=Q1,J1
    assert sum(s["source_purchase"] for s in states)==states[-1]["source_residue"]-1
    assert states[-1]["weighted_rank"]==F(x-1,2)+sum(r["weighted_net"] for r in rows)
    if verify:
        labels=[(r["transport"]["h"],r["transport"]["g"],r["transport"]["next_h"]) for r in rows]
        t=compose(labels)
        assert (P,H,C)==(t["P"],t["H"],t["C"])
    bound=(((u0-1)//2).bit_length()+1)//2
    if n>=bound:assert any(s["source_lift"]==0 for s in states)
    return dict(origin=x,n=n,source_form=ternary_form((x-1)//2),
                mantissa_source_form=ternary_form((u0-1)//2),mantissa_exhaustion_bound=bound,
                states=tuple(states),rows=tuple(rows),
                first_root=next((s["index"] for s in states if s["x"]==1),None),
                source_exhaustion=next((s["index"] for s in states if s["source_lift"]==0),None),
                net=G-D)


def repeat_horizon(labels,u):
    """Exact motif repetition count from fixed-point defect, includes boundary chart.

    A zero defect and matching initial cylinder means actual periodic state;
    otherwise repeated copies consume binary order of the defect.
    """
    if type(u) is not int or u<1 or u%2==0:raise ValueError("positive odd mantissa")
    t=compose(labels)
    if not t["labels"] or t["labels"][0][0]!=t["labels"][-1][2]:
        raise ValueError("nonempty closed chart motif")
    P,H,C=t["P"],t["H"],t["C"];a=vp(P);defect=(P-H)*u-C
    # Repeating map p obeys defect(f(u))=(H/P)*defect(u).
    if defect==0:
        assert u%t["modulus"]==t["residue"]
        return dict(cylinder=t,origin_mantissa=u,defect=0,count=None,periodic=True)
    b=vp(defect);count=max(0,(b-1)//a)
    return dict(cylinder=t,origin_mantissa=u,defect=defect,depth=b,count=count,periodic=False)


def simple_bad_exit(u,verify=True):
    """Complete exit law for h=2,g=1,h_next=2 (uncompensated +1/3)."""
    t=repeat_horizon(((2,1,2),),u);m=t["count"];assert m is not None
    q=u+1;b=vp(q);assert t["depth"]==b and m==(b-1)//3
    v=9**m*q//8**m-1;j=vp(v+1);assert j==b-3*m and j in (1,2,3)
    r=return_step(4*v-1,verify)
    if j==1:assert r["compensates"];kind="COMPENSATED"
    elif j==2:assert not r["compensates"] and r["next_h"]==1;kind="TO_ALWAYS_COMPENSATING_CHART"
    else:assert not r["compensates"] and r["next_h"]>=3;kind="TO_DEEPER_CHART"
    return dict(origin=4*u-1,mantissa=u,repetitions=m,exit_mantissa=v,exit_depth=j,
                kind=kind,exit=r)


def compensation_mass(H):
    """Exact finite partial Haar mass and rational remainder enclosure."""
    if type(H) is not int or H<1:raise ValueError("positive depth cutoff")
    rows=tuple(dict(h=h,g_min=threshold(h),mass=F(1,2**(h+threshold(h)-1))) for h in range(1,H+1))
    lo=sum((r["mass"] for r in rows),F(0));return dict(cutoff=H,rows=rows,lower=lo,upper=lo+F(1,2**H))


def compensated_horizon(x):
    """Sharp bound from the uniform 3/4 rank contraction, CONDITIONAL.

    This routine does not certify that the returns actually compensate.
    """
    chart(x);r=(x-1)//2
    if r==0:return 0
    n=0;a=b=1
    while a*r>=b:n+=1;a*=3;b*=4
    return n


def resonance_lift(h,g,j,depth):
    """Same dyadic transition class, prescribed new ternary depth.

    If v3(C)<h the output depth is rigid. Otherwise, arbitrary depth >=h
    is CRT-realizable with a positive source; these are moving origins.
    """
    if type(depth) is not int or depth<0:raise ValueError("nonnegative depth")
    t=transition(h,g,j);b=vp(t["C"],3)
    if b<h:
        if depth!=b:raise ValueError("rigid ternary depth")
        u=t["residue"]
    else:
        if depth<h:raise ValueError("depth below divisibility floor")
        m=3**(depth-h+1);q=(3**(depth-h)-t["C"]//3**h)%m
        u=t["residue"]+t["modulus"]*((q-t["residue"])*pow(t["modulus"],-1,m)%m)
    r=return_step(2**h*u-1,False)
    assert (r["h"],r["g"],r["next_h"])==(h,g,j)
    assert r["ternary_carry"]["endpoint_depth"]==depth
    return r
