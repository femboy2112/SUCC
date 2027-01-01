"""Paid Gamma rank transport and parity-complete spectral reflection.

Exact symbolic phases and signed shifts; numerical DFT only as a probe.
The bilateral rank extension is a periodic comparison, not a claim about
negative Collatz or the trajectory after the finite paid word.
"""
from fractions import Fraction as F
from math import gcd,ceil,floor,comb
from observational_succ.talisman_residual_transport import (
    transport_trace,transport_history,transport_zappa,dft,_marked_native,
)
from observational_succ.talisman_causal_machine import nat_address


def affine_pair(a,L,b,M):
    """R(q)=a+Lq -> S(q)=b+Mq, with *unreduced* common rank origin."""
    if any(type(x) is not int for x in (a,L,b,M)) or min(L,M)<1:
        raise ValueError("integer origins and positive strides")
    alpha=F(M,L);delta=F(b,alpha)-a
    return dict(a=a,L=L,b=b,M=M,alpha=alpha,delta=delta,
                intercept=alpha*delta,head_radius=max(F(1),2*abs(delta)))


def gate_pair(g):
    """Actual joint source progression of TR-02, including native K."""
    if not g["compatible"]:return dict(gate=g,pair=None,empty=True)
    P,H,C=(g["gamma"][k] for k in "PHC")
    r,L=g["source_joint_residue"],g["source_joint_modulus"]
    assert (H*r+C)%P==0 and H*L%P==0
    y,M=(H*r+C)//P,H*L//P
    c,d=g["old"]["c"],g["new"]["c"]
    t=g["old"]["offset"]["rebased_anchor"];u=g["new"]["offset"]["rebased_anchor"]
    assert (r+t)%3**c==0 and (y+u)%3**d==0 and L%3**c==0 and M%3**d==0
    A=affine_pair((r+t)//3**c,L//3**c,(y+u)//3**d,M//3**d)
    K=g["signed_carry"]
    assert A["alpha"]==F(H*3**c,P*3**d)
    assert A["delta"]==F(K,H*3**c)
    return dict(gate=g,pair=A,empty=False,source_integer=(r,L),
                target_integer=(y,M),source_anchor=t,target_anchor=u,
                source_depth=c,target_depth=d,signed_carry=K)


def rank_value(A,q):
    if type(q) is not int:raise ValueError("integer rank")
    return A["a"]+A["L"]*q,A["b"]+A["M"]*q


def join_pairs(A,B,d=6):
    """Pull back the middle arithmetic progressions before composition."""
    if type(d) is not int or d<1:raise ValueError("positive rank modulus")
    g=gcd(A["M"],B["L"]);diff=B["a"]-A["b"]
    if diff%g:return dict(first=A,second=B,compatible=False,gcd=g,delta_middle=diff)
    p=B["L"]//g;r=A["M"]//g
    q0=(diff//g*pow(r,-1,p))%p
    v0=(A["b"]+A["M"]*q0-B["a"])//B["L"]
    mid=A["b"]+A["M"]*q0;stride=A["M"]*p
    assert (mid,stride)==(B["a"]+B["L"]*v0,B["L"]*r)
    AB=affine_pair(A["a"]+A["L"]*q0,A["L"]*p,B["b"]+B["M"]*v0,B["M"]*r)
    assert AB["alpha"]==A["alpha"]*B["alpha"]
    assert AB["delta"]==A["delta"]+B["delta"]/A["alpha"]
    return dict(first=A,second=B,compatible=True,gcd=g,delta_middle=diff,
                first_rank=(q0,p),second_rank=(v0,r),middle=(mid,stride),pair=AB,
                first_rank_image=tuple((q0+p*k)%d for k in range(d)),
                second_rank_image=tuple((v0+r*k)%d for k in range(d)),
                first_rank_image_size=d//gcd(p,d),second_rank_image_size=d//gcd(r,d))


def _endpoint(A,side,d):
    if type(d) is not int or d<1 or side not in ("source","target"):
        raise ValueError("endpoint/rank domain")
    a,L=(A["a"],A["L"]) if side=="source" else (A["b"],A["M"])
    return a,L,d*L


def rank_cells(A,d=6):
    """Common rank torsor; retain actual offset and CRT coordinates."""
    a,L,m=_endpoint(A,"source",d);b,M,n=_endpoint(A,"target",d)
    return tuple(dict(rank=k,source_residue=(a+L*k)%m,target_residue=(b+M*k)%n,
                      source_integer=a+L*k,target_integer=b+M*k,
                      binary=k%2 if d==6 else None,ternary=k%3 if d==6 else None)
                 for k in range(d))


def rank_injection(A,f,side):
    """Dense only for small controls; use phase certificates on native big m."""
    a,L,m=_endpoint(A,side,len(f));v=[0]*m
    for k,u in enumerate(f):v[(a+L*k)%m]=u
    return tuple(v)


def rank_apply(A,v,adjoint=False,d=6):
    a,L,m=_endpoint(A,"source",d);b,M,n=_endpoint(A,"target",d)
    if adjoint:a,L,m,b,M,n=b,M,n,a,L,m
    if len(v)!=m:raise ValueError("ambient domain")
    f=tuple(v[(a+L*k)%m] for k in range(d))
    out=[0]*n
    for k,u in enumerate(f):out[(b+M*k)%n]=u
    return tuple(out)


def fourier_kernel(A,j,k,d=6):
    """Exact turn exponent and normalization squared for F_t U F_s^*."""
    a,L,m=_endpoint(A,"source",d);b,M,n=_endpoint(A,"target",d)
    if not(0<=j<n and 0<=k<m):raise ValueError("frequency domain")
    return dict(active=j%d==k%d,turn=(F(b*j,n)-F(a*k,m))%1,
                denominator_squared=L*M,source_frequency=k,target_frequency=j)


def completed_kernel(A,j,k,d=6):
    """Four roots from the even/odd phase involution S=P0-iP1.

    Each coefficient is (real, imaginary) in exact rationals. Terms are
    summed then divided by sqrt(L*M), not separately magnitude-averaged.
    """
    _,L,m=_endpoint(A,"source",d);_,M,n=_endpoint(A,"target",d)
    if not(0<=j<n and 0<=k<m):raise ValueError("frequency domain")
    terms=[]
    for r,s in ((1,1),(1,-1),(-1,1),(-1,-1)):
        q=fourier_kernel(A,r*j%n,s*k%m,d)
        coeff=(F(1,2),F(0)) if r==s else (F(0),F(r*-1,2))
        terms.append(dict(row_sign=r,column_sign=s,coefficient=coeff,**q))
    return dict(terms=tuple(terms),denominator_squared=L*M)


def kernel_value(K):
    from cmath import exp,pi
    from math import sqrt
    return sum(complex(*u["coefficient"])*exp(2j*pi*float(u["turn"]))
               for u in K["terms"] if u["active"])/sqrt(K["denominator_squared"])


def reflector(v):
    """A_m=(P_even-iP_odd) F_m, an involution, for small numeric probes."""
    g=dft(v)
    return tuple((u+g[-j])/2-1j*(u-g[-j])/2 for j,u in enumerate(g))


def parity_certificate(A,d=6):
    """Exact HS^2 of all four parity blocks, from fixed-rank traces."""
    a,L,m=_endpoint(A,"source",d);b,M,n=_endpoint(A,"target",d)
    def offset(a,L):return (-2*a//L)%d if 2*a%L==0 else None
    s,t=offset(a,L),offset(b,M)
    fs=sum(2*k%d==s for k in range(d)) if s is not None else 0
    ft=sum(2*k%d==t for k in range(d)) if t is not None else 0
    same=d if s is not None and s==t else 0
    sectors=tuple(tuple(F(d+(-1)**e*ft+(-1)**h*fs+(-1)**(e+h)*same,4)
                        for h in (0,1)) for e in (0,1))
    assert sum(map(sum,sectors))==d and min(map(min,sectors))>=0
    return dict(source_reflection_offset=s,target_reflection_offset=t,source_fixed=fs,
                target_fixed=ft,common_fixed=same,commutes=bool(same),
                commutator_hs_squared=2*(d-same),sector_hs_squared=sectors)


def pole_data(A,f,side):
    a,L,m=_endpoint(A,side,len(f))
    q=-a//L if a%L==0 else None
    return dict(zero_rank=q,zero_cell=None if q is None else q%len(f),
                res_zero=0 if q is None else -f[q%len(f)],
                res_one_numerator=sum(f),res_one_denominator_squared=m)


def head_certificate(A):
    """The *finite* index interval containing every possible sign/zero crossing."""
    B=A["head_radius"];a,L=A["a"],A["L"]
    lo=ceil((-B-a)/L);hi=floor((B-a)/L)
    return dict(radius=B,lo=lo,hi=hi,count=max(0,hi-lo+1),
                source_zero_rank=-a//L if a%L==0 else None,
                target_zero_rank=-A["b"]//A["M"] if A["b"]%A["M"]==0 else None)


def shift_term(A,h,s,epsilon):
    """Integer s>=2 coefficient in the causal Mellin shift series."""
    if type(s) is not int or s<2 or type(h) is not int or h<0 or epsilon not in (0,1):
        raise ValueError("integer test domain")
    return dict(order=h,source_argument=s+h,reflected_argument=1-s-h,
                parity=(epsilon+h)%2,coefficient=A["alpha"]**(-s)*(-1)**h*comb(s+h-1,h)*A["delta"]**h)


def shift_composition(A,B,s,epsilon,order):
    """Exact post-join coefficient convolution, including crossed parity."""
    J=join_pairs(A,B)
    if not J["compatible"]:raise ValueError("no common middle rank")
    rows=[]
    for h in range(order+1):
        direct=shift_term(J["pair"],h,s,epsilon)
        terms=[]
        for k in range(h+1):
            second=shift_term(B,k,s,epsilon)
            first=shift_term(A,h-k,s+k,second["parity"])
            assert first["parity"]==direct["parity"]
            terms.append(second["coefficient"]*first["coefficient"])
        assert sum(terms)==direct["coefficient"]
        rows.append(dict(direct=direct,terms=tuple(terms)))
    return dict(join=J,s=s,parity=epsilon,orders=tuple(rows))


def finite_mellin_probe(A,f,s,epsilon,lo,hi,order):
    """Exact finite-rank test of analytic series, with certified remainder.

    Half signed bilateral sums match parity Dirichlet coefficients. The head
    is paid exactly on both sides, including absent zeros. Omitting it or
    flipping delta is not silently absorbed into a fitted offset.
    """
    if order<s or lo>hi or not f:raise ValueError("probe window/order")
    if any(not isinstance(u,(int,F)) for u in f):raise ValueError("rational amplitudes")
    def val(x,e,p):return F((1 if x>0 else (-1)**e),2*abs(x)**p) if x else F(0)
    target=source_head=target_head=estimate=bound=F(0);head=[];tails=[]
    for q in range(lo,hi+1):
        x,y=rank_value(A,q);w=f[q%len(f)]
        assert y==A["alpha"]*(x+A["delta"])
        target+=w*val(y,epsilon,s)
        if abs(x)<=A["head_radius"]:
            source_head+=w*val(x,epsilon,s);target_head+=w*val(y,epsilon,s)
            head.append((q,x,y,w));continue
        assert x*y>0
        z=abs(A["delta"]/x);assert z<F(1,2) or z==0
        tail=sum(shift_term(A,h,s,epsilon)["coefficient"]*w*val(x,(epsilon+h)%2,s+h)
                 for h in range(order+1))
        estimate+=tail
        ratio=z*F(s+order+1,order+2);assert ratio<1
        B=abs(w)*abs(val(x,epsilon,s))*A["alpha"]**(-s)*comb(s+order,order+1)*z**(order+1)/(1-ratio)
        bound+=B;tails.append((q,x,y,w,tail,B))
    estimate+=target_head;error=target-estimate
    assert abs(error)<=bound
    return dict(pair=A,amplitudes=tuple(f),s=s,parity=epsilon,order=order,window=(lo,hi),
                head=tuple(head),tails=tuple(tails),source_head=source_head,target_head=target_head,
                target=target,estimate=estimate,error=error,bound=bound)


def reflect_trace(x,n):
    """Authenticate actual rank and its terminal/zero comparison boundary."""
    T=transport_trace(x,n);out=[]
    for B in T["blocks"]:
        G=gate_pair(B["gate"]);A=G["pair"];q,r=divmod(B["old_residual"]-A["a"],A["L"])
        assert r==0 and rank_value(A,q)==(B["old_residual"],B["new_residual"])
        assert A["delta"]==F(B["signed_carry"],B["gamma"]["H"]*3**B["old_c"])
        H=head_certificate(A);cells=rank_cells(A);P=parity_certificate(A)
        rho=A["delta"]/B["old_residual"]
        assert B["old_residual"]>=3 and rho>-1
        assert B["normalized_before"]>=F(2*x,3) and B["normalized_after"]>=F(2*x,3)
        assert rho==B["normalized_transport"]/B["normalized_before"]
        assert 1+rho==B["normalized_after"]/B["normalized_before"]
        actual_head=H["lo"]<=q<=H["hi"]
        assert actual_head==(abs(rho)>=F(1,2))
        f=tuple(int(k==q%6) for k in range(6))
        # weight at the actual selected rank, not all six independent cells
        weights=dict(signed=B["normalized_transport"],old_clock_price=B["primitive_price"])
        out.append(dict(mark=nat_address((62,B["i"],B["j"])),native=B,gate=G,
                        rank=q,cell=q%6,cells=cells,head=H,parity=P,relative_shift=rho,actual_in_head=actual_head,
                        unit_poles=tuple(pole_data(A,(1,)*6,z) for z in ("source","target")),
                        actual_poles=tuple(pole_data(A,f,z) for z in ("source","target")),
                        amplitudes={k:tuple(w*u for u in f) for k,w in weights.items()},
                        dual_sample=completed_kernel(A,q%6,q%6)))
    joins=[]
    for L,R in zip(out,out[1:]):
        J=join_pairs(L["gate"]["pair"],R["gate"]["pair"]);assert J["compatible"]
        q,rem=divmod(L["rank"]-J["first_rank"][0],J["first_rank"][1]);assert rem==0
        assert R["rank"]==J["second_rank"][0]+J["second_rank"][1]*q
        assert rank_value(J["pair"],q)==(L["native"]["old_residual"],R["native"]["new_residual"])
        joins.append(dict(parent_marks=(L["mark"],R["mark"]),join=J,actual_rank=q))
    distinct=tuple(b for b in out if T["native"]["rows"][b["native"]["j"]]["parent"]["distinct_source_prefix"])
    variation=sum((abs(b["relative_shift"]) for b in distinct),F(0))
    cap=F(3,2)*(9*2**40-7)
    observed_cap=F(3,2*x)*T["distinct_signed_variation"]
    assert variation<=observed_cap<=cap
    large=sum(b["actual_in_head"] for b in distinct)
    assert large<=2*variation
    # Exact normalized shift product telescopes on the complete link chain.
    gain=F(1)
    for b in out:gain*=1+b["relative_shift"]
    assert gain==(out[-1]["native"]["normalized_after"]/out[0]["native"]["normalized_before"] if out else 1)
    return dict(native=T,links=tuple(out),joins=tuple(joins),
                distinct_relative_variation=variation,distinct_relative_cap=observed_cap,
                uniform_relative_cap=cap,distinct_actual_head_count=large,relative_gain=gain)


def reflect_zappa(x,n,M):
    """Decorate every native pair without changing lag, signed weight or roof.

    Separable rank lifting is a representation, not a new scalar RZ statistic.
    No weight is substituted for its phase, and null events remain present.
    """
    T=reflect_trace(x,n+1);H=transport_history(x,n);Z=transport_zappa(H,M)
    assert T["native"]==H["trace"]
    ids={b["native"]["j"]:b for b in T["links"]}
    marks=_marked_native(Z["native"])["marks"]
    index={m:i for i,m in enumerate(marks)}
    labels=((-1,-1),(-1,1),(1,-1),(1,1))
    E=[]
    for p in Z["events"]:
        v=p["parent"]
        while "pair" not in v or "raw_lag" not in v:v=v["parent"]
        i,j=(index[m] for m in v["pair"]["marks"])
        shifts={}
        for shift,name in ((0,"before"),(1,"after")):
            L=ids.get(i+shift);R=ids.get(j+shift);w={}
            for kind in Z["weights"]:
                tensors=[]
                for sig,tau in labels:
                    a=sum(L["amplitudes"][kind]) if L and L["native"]["new_sign"]==sig else F(0)
                    b=sum(R["amplitudes"][kind]) if R and R["native"]["new_sign"]==tau else F(0)
                    tensors.append(a*b)
                assert tuple(tensors)==p["weights"][kind][name+"_weight"]
                w[kind]=tuple(tensors)
            shifts[name]=dict(clock_pair=(i+shift,j+shift),
                              source=None if L is None else L["mark"],
                              target=None if R is None else R["mark"],
                              rank_cell_pair=None if L is None or R is None else (L["cell"],R["cell"]),
                              tensor_cell_weights=w)
        E.append(dict(native=p,raw_lag=v["raw_lag"],block_lag=v["block_lag"],
                      before=shifts["before"],after=shifts["after"]))
    return dict(native=Z,trace=T,events=tuple(E),spectra=Z["spectra"])
