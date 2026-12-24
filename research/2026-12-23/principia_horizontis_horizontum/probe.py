"""Certified signed cross-horizon receipts; no floating point or zero coordinates."""
from fractions import Fraction as Q
from math import comb, prod
from pathlib import Path
import importlib.util, json
P=Path(__file__).resolve().parents[1]/"principia_cohaerentiae_transversae"/"probe.py"
S=importlib.util.spec_from_file_location("tr_parent",P)
TR=importlib.util.module_from_spec(S);S.loader.exec_module(TR)
AC,CO,TP=TR.AC,TR.CO,TR.TP
I,add,sub,mul,scale,grid,log=TR.I,TR.add,TR.sub,TR.mul,TR.scale,TR.grid,TR.log
R=TR.R

def overlap(a,b):
    assert AC.intersects(a,b),(grid(a),grid(b))

def isum(xs):
    y=I(0)
    for x in xs:y=add(y,x)
    return y

def prod_integral(A,c,E,d,l,u):
    """(A-c*x)(E-d*x) / x^2, on rational [l,u]."""
    return add(sub(scale(mul(A,E),1/l-1/u),
                   mul(add(scale(A,d),scale(E,c)),sub(log(u),log(l)))),
               I(c*d*(u-l)))

def mass(logs,l,u):
    if l==u:return I(0)
    return sub(R(logs,u),R(logs,l))

def prefix_affine(logs,L,U,x,q):
    if x<q*L:return I(0),Q(0)
    if x>=q*U:return mass(logs,L,U),Q(0)
    p=x/q
    return sub(TR.ungrid(logs[p.numerator//p.denominator]),R(logs,L)),1/q

def response(logs,L,U,x):
    A,c=prefix_affine(logs,L,U,x,Q(1))
    E,d=prefix_affine(logs,L,U,x,Q(2))
    return sub(A,scale(E,2)),c-2*d

def direct(logs,B,d,X=None,defect=False):
    """Independent observation-axis sweep of two block responses."""
    B,d=Q(B),Q(d);A=(B,B+d);E=(2*B,2*(B+d))
    end=4*(B+d);cut=end if X is None else Q(X)
    cuts={Q(1),cut}
    for L,U in (A,E):
        cuts.update(q*z for q in (1,2) for z in ({L,U}|{Q(n) for n in range(int(L)+1,int(U)+1) if L<n<U}) if 1<q*z<cut)
    cuts=sorted(cuts)
    cross=norm=I(0)
    for l,u in zip(cuts,cuts[1:]):
        a,c=response(logs,*A,l);e,f=response(logs,*E,l)
        cross=add(cross,prod_integral(a,c,e,f,l,u))
        z=sub(e,a)
        if defect:
            z=add(z,sub(scale(mass(logs,*A),int(l>=B)-2*int(l>=2*B)),
                        scale(mass(logs,*E),int(l>=2*B)-2*int(l>=4*B))))
        norm=add(norm,prod_integral(z,f-c,z,f-c,l,u))
    if X is None:
        a,e=mass(logs,*A),mass(logs,*E)
        cross=add(cross,scale(mul(a,e),1/end))
        if not defect:norm=add(norm,scale(CO.square(sub(a,e)),1/end))
    return cross,norm

def horizon_cuts(B,d):
    return sorted({B,B+d}|{Q(n,2) for n in range(int(2*B)+1,int(2*(B+d))+1) if B<Q(n,2)<B+d})

def triangular(logs,B,d):
    B,d=Q(B),Q(d);A=mass(logs,B,B+d);E=mass(logs,2*B,2*(B+d))
    cross=sa=sb=sm=I(0)
    cuts=horizon_cuts(B,d)
    for l,u in zip(cuts,cuts[1:]):
        a,_=prefix_affine(logs,B,B+d,l,Q(1))
        e=sub(TR.ungrid(logs[int(2*l)]),R(logs,2*B))
        cross=add(cross,prod_integral(sub(A,a),Q(-1),e,Q(2),l,u))
        sa=add(sa,prod_integral(a,Q(1),a,Q(1),l,u))
        z=sub(add(e,scale(a,2)),A)
        sm=add(sm,prod_integral(z,Q(4),z,Q(4),l,u))
        w=sub(add(A,E),scale(e,2))
        sb=add(sb,prod_integral(w,Q(-4),w,Q(-4),l,u))
    norm=isum([sa,scale(sm,Q(1,2)),scale(sb,Q(1,4)),
              scale(CO.square(A),1/(B+d)-1/(2*B)),
              scale(CO.square(add(A,E)),1/(2*(B+d))-1/(4*B)),
              scale(CO.square(sub(A,E)),1/(4*(B+d)))])
    return cross,norm,A,E

def binomial_cap(marks,L,U):
    l,u=int(L),int(U);k=u-l
    assert 0<=k<=l
    raw=prod(m[0] for m in marks[l+1:u+1] if m)
    c=comb(u,k)
    assert c%raw==0
    return raw,add(log(raw),I(U-L))

def grid_cells(logs,L,U):
    L,U=Q(L),Q(U)
    from math import isqrt
    cut={L,U}
    for j in range(1,isqrt(int(2*U))+3):
        cut.update(x for x in (Q(j*j),Q(j*j,2)) if L<x<U)
    cut=sorted(cut)
    return [(TR.rounded(u),mass(logs,l,u)) for l,u in zip(cut,cut[1:])]

def grid_cross(logs,B,d):
    A=grid_cells(logs,B,B+d);E=grid_cells(logs,2*B,2*(B+d))
    pair=isum(scale(mul(v,w),TR.step_kernel(p,q)) for p,v in A for q,w in E)
    cuts=sorted({p[1] for p,v in A}|{q[0] for q,w in E})
    sweep=I(0)
    for l,u in zip(cuts,cuts[1:]):
        a=isum(scale(v,p[2]) for p,v in A if p[1]>l)
        e=isum(w for q,w in E if q[0]<=l)
        sweep=add(sweep,scale(mul(a,e),1/Q(l)-1/Q(u)))
    overlap(pair,sweep)
    raw=I(0);debt=I(0)
    for p,v in A:
        for q,w in E:
            P=(p[0],p[1],Q(2));Qp=(q[0],q[1],Q(2))
            raw=add(raw,scale(mul(v,w),TR.step_kernel(P,Qp)))
            # explicit three terms g*d, d*g, d*d (not raw minus balanced)
            k=(q[2]-2)*(1/Q(max(p[0],q[1]))-p[2]/max(p[1],q[1]))
            k+=(p[2]-2)*(1/Q(max(p[1],q[0]))-q[2]/max(p[1],q[1]))
            k+=(p[2]-2)*(q[2]-2)/max(p[1],q[1])
            debt=add(debt,scale(mul(v,w),k))
    overlap(raw,add(pair,debt))
    return dict(balanced=grid(pair),discrete_triangle=grid(sweep),raw=grid(raw),rounding_cross=grid(debt))

def window_receipt(marks,logs,B,d,mutation=False):
    B,d=Q(B),Q(d)
    cross,norm,A,E=triangular(logs,B,d)
    x,y=direct(logs,B,d);overlap(x,cross);overlap(y,norm)
    X=4*(B+d)
    c,z=direct(logs,B,d,X)
    overlap(cross,add(c,scale(mul(A,E),1/X)))
    overlap(norm,add(z,scale(CO.square(sub(A,E)),1/X)))
    diag=add(scale(CO.square(A),1/B),scale(CO.square(E),1/(2*B)))
    _,vector_err=direct(logs,B,d,defect=True)
    out=dict(vector_error=grid(vector_err),B=str(B),delta=str(d),A=grid(A),E=grid(E),cross=grid(cross),cross_direct=grid(x),
             full_energy=grid(norm),direct_energy=grid(y),finite_cross=grid(c),finite_energy=grid(z),
             tail_cross=grid(scale(mul(A,E),1/X)),tail_energy=grid(scale(CO.square(sub(A,E)),1/X)),
             diagonal=grid(diag),signed_defect=grid(sub(norm,diag)),square_grid=grid_cross(logs,B,d))
    if not mutation:
        p,V=binomial_cap(marks,B,B+d);q,W=binomial_cap(marks,2*B,2*(B+d))
        err=scale(mul(V,W),d/B**2)
        assert max(abs(cross[0]),abs(cross[1]))<=err[1]
        cap=scale(CO.square(add(V,W)),4*d/B**2)
        assert max(abs(sub(norm,diag)[0]),abs(sub(norm,diag)[1]))<=cap[1]
        vector_cap=scale(CO.square(add(V,W)),3*d/B**2)
        assert vector_err[1]<=vector_cap[1]
        out.update(vector_cap=grid(vector_cap),P=str(p),Q=str(q),variation=[grid(V),grid(W)],cross_cap=grid(err),diagonal_defect_cap=grid(cap))
    return out

def qv(marks,B,C):
    B,C=Q(B),Q(C);jumps={}
    for n in range(2,int(2*C)+1):
        if not marks[n]:continue
        w=log(marks[n][0])
        if B<n<=C:jumps.setdefault(Q(n),[]).append(((Q(n),Q(2*n),Q(2)),scale(w,-1)))
        if B<Q(n,2)<=C:jumps.setdefault(Q(n,2),[]).append(((Q(n),Q(2*n),Q(2)),w))
    gram=I(0);sim=[]
    for t,ps in jumps.items():
        if len(ps)==2:
            assert marks[int(t)][0]==marks[2*int(t)][0]==2
            assert TR.step_kernel(ps[0][0],ps[1][0])==0
            sim.append(str(t))
        gram=add(gram,isum(scale(mul(a,b),TR.step_kernel(p,q)) for p,a in ps for q,b in ps))
    diag=isum(scale(CO.square(log(marks[n][0])),Q(1,n)) for n in range(int(B)+1,int(2*C)+1) if marks[n] for _ in range(int(B<n<=C)+int(2*B<n<=2*C)))
    overlap(gram,diag)
    return dict(B=str(B),C=str(C),jump_sites=len(jumps),simultaneous_binary=sim,gram=grid(gram),diagonal=grid(diag))

def state_work(logs,B,d):
    B,d=Q(B),Q(d);F=(B,2*B);A=(B,B+d);E=(2*B,2*(B+d))
    end=4*(B+d);cuts={Q(1),end}
    for L,U in (F,A,E):
        cuts.update(q*z for q in (1,2) for z in ({L,U}|{Q(n) for n in range(int(L)+1,int(U)+1) if L<n<U}))
    cuts=sorted(cuts);w=I(0)
    for l,u in zip(cuts,cuts[1:]):
        f,c=response(logs,*F,l);a,g=response(logs,*A,l);e,h=response(logs,*E,l)
        w=add(w,prod_integral(f,c,sub(e,a),h-g,l,u))
    tail=scale(mul(scale(mass(logs,*F),-1),sub(mass(logs,*A),mass(logs,*E))),1/end)
    w=add(w,tail)
    _,N=direct(logs,B,d)
    work=add(scale(w,2),N)
    X=TR.ungrid(TR.block_energy(logs,B)["direct"])
    Y=TR.ungrid(TR.block_energy(logs,B+d)["direct"])
    overlap(work,sub(Y,X))
    return work

def priced_work(logs,j0,J):
    # a=3/2, integral of B^-a on a square window = 2(1/j-1/(j+1)).
    G=[TR.ungrid(TR.block_energy(logs,j*j)["direct"]) for j in range(j0,J+1)]
    W=[state_work(logs,j*j,2*j+1) for j in range(j0,J)]
    direct_price=isum(scale(g,2*(Q(1,j)-Q(1,j+1))) for j,g in zip(range(j0,J+1),G))
    reconstructed=add(scale(G[0],2*(Q(1,j0)-Q(1,J+1))),
                      isum(scale(w,2*(Q(1,k+1)-Q(1,J+1))) for k,w in zip(range(j0,J),W)))
    overlap(direct_price,reconstructed)
    return dict(j0=j0,J=J,states=[grid(g) for g in G],work=[grid(w) for w in W],
                direct=grid(direct_price),retained_endpoint_budget=grid(reconstructed))

def atom_check():
    B=Q(17,2);count=0
    for u in [Q(i,6) for i in range(9)]:
        for v in [Q(i,8) for i in range(13)]:
            p=(B+u,2*(B+u),Q(2));q=(2*(B+v),4*(B+v),Q(2))
            k=max(Q(0),u-v)/((B+u)*(B+v))
            assert k==TR.step_kernel(p,q)==TR.brute_gram(p,q)
            base=(B,2*B,Q(2))
            assert TR.step_kernel(p,p)+TR.step_kernel(base,base)-2*TR.step_kernel(p,base)==3*(1/B-1/(B+u))
            count+=1
    return count

def receipt():
    N=240
    tab=TP.rows(N);marks=TP.clock_labels(tab)
    assert marks==CO.labels(N)==CO.marks_by_lcm(N)
    logs=CO.prefix_logs(marks)
    fake=CO.prefix_logs(marks,fake_at=6)
    rows=[window_receipt(marks,logs,B,d) for B,d in ((4,2),(9,7),(16,9),(36,13),(64,17),(Q(43,2),Q(13,4)),(Q(97,3),Q(19,5)))]
    control=window_receipt(marks,fake,4,2,mutation=True)
    assert control["A"]!=rows[0]["A"]
    return dict(atom_pairs=atom_check(),marks=marks,origin=grid(I(-1)),windows=rows,fake_six=control,
                priced_work=priced_work(logs,3,8),qv=[qv(marks,4,16),qv(marks,Q(43,2),64),qv(marks,64,120)],
                RH_PROVED=False,global_coercivity_proved=False,no_zero_coordinates=True)
if __name__=="__main__":print(json.dumps(receipt(),sort_keys=True,separators=(",",":")))
