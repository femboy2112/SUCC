"""Exact source-endpoint controls. No external digits, and no statistical proof."""
from __future__ import annotations

from fractions import Fraction as Q
from math import comb, factorial, isqrt
import json
from hashlib import sha256

from observational_succ.bbp_natural_carrier import orbit_prefix, source_tail_enclosure

B=16
D=[Q(4),Q(-4),Q(0),Q(2),Q(-1)]
P=[Q(4),Q(0),Q(0),Q(-2),Q(-1),Q(-1)]


def r(n):
    return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)


def trim(a):
    a=list(map(Q,a))
    while len(a)>1 and a[-1]==0: a.pop()
    return a or [Q()]


def add(a,b):
    out=[Q()] * max(len(a),len(b))
    for i,x in enumerate(a): out[i]+=x
    for i,x in enumerate(b): out[i]+=x
    return trim(out)


def scale(a,x): return trim([x*c for c in a])


def mul(a,b):
    out=[Q()]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: out[i+j]+=x*y
    return trim(out)


def shift(a,k): return [Q()]*k+list(a)


def power(a,k):
    ans=[Q(1)]
    for _ in range(k): ans=mul(ans,a)
    return ans


def polydiv(a,b):
    a,b=trim(a),trim(b)
    if b==[0]: raise ZeroDivisionError
    q=[Q()]*max(1,len(a)-len(b)+1)
    while a!=[0] and len(a)>=len(b):
        k=len(a)-len(b); v=a[-1]/b[-1]
        q[k]+=v
        a=add(a,shift(scale(b,-v),k))
    return trim(q),a


def inverse_mod(a,w):
    r0,r1=trim(a),trim(w)
    s0,s1=[Q(1)],[Q()]
    while r1!=[0]:
        q,rem=polydiv(r0,r1)
        r0,r1=r1,rem
        s0,s1=s1,add(s0,scale(mul(q,s1),-1))
    if len(r0)!=1: raise ValueError("not coprime")
    return polydiv(scale(s0,1/r0[0]),w)[1]


def evaluate(a,x):
    out=Q()
    for c in reversed(a): out=out*x+c
    return out


def derivative(a,j):
    out=list(a)
    for _ in range(j):
        out=trim([i*out[i] for i in range(1,len(out))])
    return out


def moment(a,k=0):
    return sum((c/Q(k+i+1) for i,c in enumerate(a)),Q())


def series(num,den,depth):
    out=[]
    for j in range(depth+1):
        out.append(((num[j] if j<len(num) else 0)-
                    sum(den[i]*out[j-i] for i in range(1,min(j+1,len(den)))))/den[0])
    return out


def jet(n,j,end):
    """Full rational local coefficient method, multiply by factorial."""
    if end==0:
        if j<8*n: return Q()
        return factorial(j)*series([Q(1),Q(-1)],D,j-8*n)[j-8*n]
    if end==1:
        c=series([Q(),Q(-1)],[Q(1),Q(-2),Q(),Q(-2),Q(-1)],j)
        return factorial(j)*sum(c[j-i]*comb(8*n,i) for i in range(min(8*n,j)+1))
    raise ValueError("endpoint must be 0 or 1")


def boundary(n,j): return jet(n,j,1)-jet(n,j,0)


def pell_coeffs(J):
    p=[0,1]
    for _ in range(J+2): p.append(2*p[-1]+p[-2])
    return [p[j//2+1]*p[j//2+1+j%2] for j in range(J+1)]


def param_force(n,x):
    x=Q(x)
    return (4*x**(8*n-7)/Q(8*n-7)
            -2*x**(8*n-4)/Q(8*n-4)
            -x**(8*n-3)/Q(8*n-3)
            -x**(8*n-2)/Q(8*n-2))


def param_state(n,x):
    U=Q()
    for j in range(1,n+1):
        U=B*U+param_force(j,x)
    return U


def native_fold_endpoint(n,target):
    # target is desired positive magnitude, eta=sqrt(2*target).
    # Rational approximation plus an even numerator with odd denominator.
    q=4**n
    eta=Q(isqrt(2*target*q*q),q)
    d=q*q+1
    return Q(2*round(d*(1-eta/q)/2),d)


def fold_receipt(times=(3,8,19),target=15):
    out=[]
    for n in times:
        x=native_fold_endpoint(n,target)
        U=param_state(n,x)
        orig=param_state(n,Q(1))
        shift=orig-U
        err=abs(shift-target)
        # Exact comparison (no floating point) in the real fold.
        # x approximates 1, but is even at 2.
        assert x.numerator%2==0 and x.denominator%2==1
        assert z(U)==0
        out.append({"n":n,"target":target,"z_before":z(orig),"z_moved":z(U),
                    "binary_increment":(z(U)-z(orig))%16,
                    "error_lt_1":err<1,"error_lt_1_16":err<Q(1,16),
                    "error_lt_1_256":err<Q(1,256)})
    return out


def two_endpoint_receipt():
    out=[]
    for n in (6,10,17):
        x=native_fold_endpoint(n,2) # eta=sqrt(4), upper loss 2
        y=Q(12,16**n)             # lambda=12, lower loss 3
        U=param_state(n,Q(1))
        upper=U-param_state(n,x)
        lower=param_state(n,y)
        assert 0<y<x<1
        assert param_force(1,x)-param_force(1,y)<r(1)
        out.append({"n":n,"upper_loss_near_2":abs(upper-2)<Q(1,16),
                    "lower_loss_near_3":abs(lower-3)<Q(1,16),
                    "joint_loss_near_5":abs(upper+lower-5)<Q(1,16),
                    "first_force_changed":True})
    return out


def ledger(count):
    U=[Q()]
    for n in range(1,count+1): U.append(B*U[-1]+r(n))
    return U


def interval_B(U,n,m):
    L=m-n
    if L<=0:
        if L==0: return Q()
        return -interval_B(U,m,n)*Q(B)**L
    return sum((B**(m-j)*r(j) for j in range(n+1,m+1)),Q())


def vp(x,p):
    if not x: return None
    a,d=x.numerator,x.denominator
    result=0
    while a%p==0: result+=1; a//=p
    while d%p==0: result-=1; d//=p
    return result


def primary(x,p):
    d=x.denominator
    pk=1
    while d%p==0: d//=p; pk*=p
    if pk==1: return Q()
    return Q(x.numerator*pow(d,-1,pk)%pk,pk)


def z(x):
    return x.numerator*pow(x.denominator,-1,B)%B


def crt_pair(a,m,c,n):
    t=(c-a)*pow(m,-1,n)%n
    return a+m*t,m*n


def pole_crt(bank,depths,binary_bits,tag):
    n,M=tag,1<<binary_bits
    for p,a in zip(bank,depths):
        mod=p**(a+1)
        c=(7+p**a)*pow(8,-1,mod)%mod
        n,M=crt_pair(n,M,c,mod)
    if n==0: n=M
    for p,a in zip(bank,depths):
        assert vp(r(n),p)==-a
    return {"bank":list(bank),"depths":list(depths),"time":n,"progression":M,
            "binary_bits":binary_bits,"binary_tag":tag}


def prime_pair_receipt(count):
    U=ledger(count)
    active=sum(vp(x,17) is not None and vp(x,17)<0 for x in U)
    pairs=0; retained=0; leading_twist=0; witnesses=[]
    for n in range(1,count+1):
        if primary(U[n],17)==0: continue
        for m in range(n+1,min(count,n+45)+1):
            if (z(U[m])-z(U[n]))%16!=1: continue
            pairs+=1
            L=m-n
            assert L%2==1 and pow(B,L,17)==16
            a=-vp(U[n],17)
            Bnm=U[m]-B**L*U[n]
            if primary(U[m],17)==primary(U[n],17):
                retained+=1
                assert primary(Bnm,17)==((1-B**L)*primary(U[n],17))%1
                assert vp(Bnm,17)==-a
                leading_twist+=int((Bnm*17**a).numerator*
                                   pow((Bnm*17**a).denominator,-1,17)%17==
                                   2*(U[n]*17**a).numerator*
                                   pow((U[n]*17**a).denominator,-1,17)%17)
                err=(U[m]-U[n]-1)%16
                dist=min(err,16-err)
                witnesses.append({"n":n,"m":m,"local_z":[z(U[n]),z(U[m])],
                                  "old_primary":str(primary(U[n],17)),
                                  "endpoint_primary":str(primary(Bnm,17)),
                                  "depth":a,"real_error_between_3_and_4":3<dist<4})
    assert retained==leading_twist
    return {"count":count,"nonintegral_17_states":active,
            "odd_lag_binary_deck_pairs":pairs,"exact_17_primary_retaining_pairs":retained,
            "required_leading_twist_verified":leading_twist,"witnesses":witnesses}


def solve(A,b):
    n=len(b)
    a=[list(map(Q,row))+[Q(x)] for row,x in zip(A,b)]
    for i in range(n):
        k=next(j for j in range(i,n) if a[j][i])
        a[i],a[k]=a[k],a[i]
        div=a[i][i]
        a[i]=[x/div for x in a[i]]
        for j in range(n):
            if j!=i and a[j][i]:
                v=a[j][i]
                a[j]=[x-v*y for x,y in zip(a[j],a[i])]
    return [row[-1] for row in a]


def polynomial_counterfeit(J,K):
    """Rational positive polynomial sharing endpoint/force prefix.
    Returns exact G, positive lower certificate for H, geometric order.
    """
    if J<0 or K<0: raise ValueError("negative precision")
    w=shift(power([1,-1],J+1),J+1)
    q0=inverse_mod(D,w)
    residual=add([Q(1)],scale(mul(D,q0),-1))
    assert polydiv(residual,w)[1]==[0]
    weight=mul([B]+[0]*7+[-1],[1,-1])
    W=mul(weight,w)
    matrix=[[moment(W,8*(i+j)) for i in range(K)] for j in range(K)]
    step=add([1],scale(D,Q(-1,4)))
    geom=[Q()]
    term=[Q(1)]
    Rnorm=sum(map(abs,residual))
    for N in range(1025):
        geom=add(geom,term)
        if N in (8,16,32,64,128,256,512,1024):
            H=add(q0,scale(mul(residual,geom),Q(1,4)))
            source=mul(weight,H)
            rhs=[r(j+1)-moment(source,8*j) for j in range(K)]
            coeff=solve(matrix,rhs)
            lower=Q(1,4)-Rnorm*Q(3,4)**(N+1)-sum(map(abs,coeff))
            if lower>0:
                correction=[Q()]*(max(1,8*(K-1)+1))
                for j,c in enumerate(coeff): correction[8*j]=c
                H=add(H,mul(w,correction))
                G=mul([1,-1],H)
                return G,lower,N
        term=mul(term,step)
    raise RuntimeError("finite probe cap, theorem remains existence")


def counterfeit_receipt(J,K):
    G,lower,N=polynomial_counterfeit(J,K)
    for j in range(J+1):
        assert evaluate(derivative(G,j),0)==jet(0,j,0)
        assert evaluate(derivative(G,j),1)==jet(0,j,1)
    Pnew=mul([B]+[0]*7+[-1],G)
    assert all(moment(Pnew,8*j)==r(j+1) for j in range(K))
    force=[moment(Pnew,8*j) for j in range(K+6)]
    assert all(x>y>0 for x,y in zip(force,force[1:]))
    alpha=moment(G)
    # Disclose exact alpha digest, rational size and certificate status, not huge text.
    return {"jet_order":J,"prefix":K,"polynomial_degree":len(G)-1,
            "geometric_order":N,"positive_H_lower_gt_0":lower>0,
            "later_force_changed":any(force[j]!=r(j+1) for j in range(K,K+6)),
            "alpha_rational_denominator_bits":alpha.denominator.bit_length(),
            "alpha_sha256":sha256(str(alpha).encode()).hexdigest(),
            "endpoint_matches":2*(J+1)}


def receipt():
    U=ledger(136)
    assert all(x==s.rational for x,s in zip(U,orbit_prefix(137)))
    jet_checks=0
    for n in range(25):
        assert boundary(n,1)==-1
        for j in range(11):
            for x in (0,1):
                q=shift(P,8*n)
                assert jet(n+1,j,x)==B*jet(n,j,x)-evaluate(derivative(q,j),x)
                jet_checks+=1
        assert boundary(n+1,1)-B*boundary(n,1)==15
    assert series([Q(1)],[Q(1),Q(-2),Q(),Q(-2),Q(-1)],30)==pell_coeffs(30)
    pair_checks=0
    for n,m in [(0,1),(3,11),(17,27),(50,81),(81,50),(128,64)]:
        L=m-n
        Bnm=interval_B(U,n,m)
        assert Bnm==U[m]-Q(B)**L*U[n]
        nl,nh=source_tail_enclosure(n,28)
        ml,mh=source_tail_enclosure(m,28)
        assert Q(B)**L*nl-mh<Bnm<Q(B)**L*nh-ml
        pair_checks+=1
    return {"jet_recurrence_checks":jet_checks,"coupled_endpoint_pairs":pair_checks,
            "prime_seam":prime_pair_receipt(136),
            "endpoint_fold":fold_receipt(),
            "two_endpoint_fold":two_endpoint_receipt(),
            "CRT_pole_bank":pole_crt((17,257,65537),(2,1,1),8,73),
            "counterfeit":counterfeit_receipt(3,4),
            "scope":"Exact finite coefficient, rational interval and conductor probes; proofs in LIMINA.md; no normality proof."}


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
