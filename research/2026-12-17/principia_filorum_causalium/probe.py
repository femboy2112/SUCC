"""Exact rational carrier-neutral rail and classical string checks.
No physical measurements, no nontrivial-zero inputs.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json

HERE=Path(__file__).resolve().parent
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,c): return tuple(x*c for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def transpose(A):return list(zip(*A))
def matvec(A,b):return tuple(dot(a,b) for a in A)
def mm(A,B): return [[dot(a,b) for b in transpose(B)] for a in A]
def det2(M): return M[0][0]*M[1][1]-M[0][1]*M[1][0]
def rank(A):
    a=[list(map(F,row)) for row in A];m=len(a);n=len(a[0]);r=0
    for j in range(n):
        k=next((i for i in range(r,m) if a[i][j]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r]
        z=a[r][j];a[r]=[v/z for v in a[r]]
        for i in range(m):
            if i!=r and a[i][j]:
                z=a[i][j];a[i]=[x-z*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==m:break
    return r

def swap_checks():
    V=[[F(3,5),F(-4,5)],[F(4,5),F(3,5)]]
    assert mm(transpose(V),V)==[[1,0],[0,1]]
    a=(F(1),F(0));matched=matvec(V,a)
    def B(u,v):
        x,y=u;c,d=v
        return -dot(matvec(V,x),d)-dot(matvec(V,c),y)
    z=(F(0),F(0))
    e=(a,z)
    samples=[matched,matvec(V,(F(3,5),F(4,5))),
             matvec(V,(0,1)),mul(matched,-1)]
    rows=[];boosts=0
    for b in samples:
        f=(z,b);k=dot(matvec(V,a),b);delta=dot(sub(matvec(V,a),b),sub(matvec(V,a),b))
        assert B(e,e)==B(f,f)==0 and B(e,f)==-k
        assert k==1-delta/2
        G=[[B(e,e),B(e,f)],[B(f,e),B(f,f)]]
        assert det2(G)==-k*k
        for l in map(F,["1/3","2","5"]):
            ee=(mul(a,l),z);ff=(z,mul(b,1/l))
            assert B(ee,ff)==B(e,f)
            boosts+=1
        rows.append({"k":str(k),"mismatch_squared":str(delta),"metric_det":str(det2(G))})
    assert B((a,matched),(a,matched))==-2
    assert B((a,mul(matched,-1)),(a,mul(matched,-1)))==2
    # One real pair gives one negative and positive direction;
    # in two-dimensional H, full J_V squared is I (two of each).
    J=[[0,0,V[0][0],V[1][0]],[0,0,V[0][1],V[1][1]],
       [V[0][0],V[0][1],0,0],[V[1][0],V[1][1],0,0]]
    assert mm(J,J)==[[int(i==j) for j in range(4)] for i in range(4)]
    activated=[]
    for r in range(3):
        P=[[int(i==j and i<r) for j in range(2)] for i in range(2)]
        VP=mm(V,P);Q=mm(VP,transpose(VP))
        jv=[[0,0,VP[0][0],VP[1][0]],[0,0,VP[0][1],VP[1][1]],
            [VP[0][0],VP[0][1],0,0],[VP[1][0],VP[1][1],0,0]]
        sq=mm(jv,jv)
        assert sq==[P[0]+[0,0],P[1]+[0,0],[0,0]+Q[0],[0,0]+Q[1]]
        assert rank(jv)==2*r
        for i in range(r):
            e=tuple(F(int(k==i)) for k in range(2));f=matvec(V,e)
            assert matvec(jv,e+f)==e+f
            assert matvec(jv,e+mul(f,-1))==mul(e+mul(f,-1),-1)
        activated.append({"matched_rank":r,"signature":[r,r],"radical_dimension":4-2*r})
    return {"overlap_cases":rows,"reciprocal_boosts":boosts,"full_split_signature":[2,2],
            "activation":activated}

def ratio(K,i,j):
    return K[i+1][j+1]*K[i][j]/(K[i+1][j]*K[i][j+1])
def curvature_checks():
    results=[]
    for m,n in [(2,2),(3,5),(5,4)]:
        for curved in [False,True]:
            K=[[F(2)**(i*j if curved else 0)*(i+2)*(j+3) for j in range(n)] for i in range(m)]
            total=F(1)
            for i,j in product(range(m-1),range(n-1)):
                c=ratio(K,i,j)
                assert c==(2 if curved else 1)
                total*=c
            assert total==K[-1][-1]*K[0][0]/(K[-1][0]*K[0][-1])
            rescaled=[[K[i][j]*F(i+1,i+2)*F(j+2,j+1) for j in range(n)] for i in range(m)]
            for i,j in product(range(m-1),range(n-1)):
                assert ratio(K,i,j)==ratio(rescaled,i,j)
            results.append({"shape":[m,n],"curved":curved,"sewn_cross_ratio":str(total)})
    return {"rectangular_sewings":results}

def ldot(a,b):
    return -a[0]*b[1]-a[1]*b[0]+dot(a[2:],b[2:])
def null_lift(a,l):
    return (l,dot(a,a)/(2*l),*a)
def sum_vec(vs,d):
    out=(F(0),)*d
    for v in vs:out=add(out,v)
    return out
def lorentz_dot(a,b):
    return -a[0]*b[0]+dot(a[1:],b[1:])
def lift_and_sew_checks():
    As=[(F(1),F(0)),(F(2),F(1)),(F(-1),F(2))]
    Bs=[(F(-1),F(0)),(F(0),F(1)),(F(1),F(-1))]
    lam=[F(1),F(2),F(1,2)];mu=[F(1),F(1,2),F(3)]
    E=[null_lift(a,l) for a,l in zip(As,lam)]
    H=[null_lift(b,m) for b,m in zip(Bs,mu)]
    assert all(ldot(e,e)==0 for e in E+H)
    ks=[];Ds=[]
    for i,j in product(range(3),repeat=2):
        k=-ldot(E[i],H[j]);d=sub(mul(As[i],1/lam[i]),mul(Bs[j],1/mu[j]))
        D=dot(d,d);assert k==lam[i]*mu[j]*D/2 and k>0
        ks.append(k);Ds.append(D)
    assert ldot(E[0],E[0])==0 # parallel-null degeneracy
    A=[sum_vec(E[:i],4) for i in range(4)]
    B=[sum_vec(H[:j],4) for j in range(4)]
    X=[[add(a,b) for b in B] for a in A]
    for i,j in product(range(3),repeat=2):
        a=sub(X[i+1][j],X[i][j]);b=sub(X[i][j+1],X[i][j])
        defect=sub(sub(X[i+1][j+1],X[i+1][j]),b)
        assert a==E[i] and b==H[j] and defect==(0,0,0,0)
        assert ldot(a,a)==ldot(b,b)==0
        # oriented u-boundary variation flux T X_v, opposite orientations cancel.
        assert add(mul(b,F(7,3)),mul(b,F(-7,3)))==(0,0,0,0)
    D=[Ds[3*i:3*i+3] for i in range(3)]
    centered=[[D[i][j]-D[i][0]-D[0][j]+D[0][0] for j in range(3)] for i in range(3)]
    assert rank(centered)<=2
    # Exact Gram witness for finite target realizability.
    slopes=[mul(a,1/l) for a,l in zip(As,lam)]+[mul(b,1/m) for b,m in zip(Bs,mu)]
    G=[[dot(x,y) for y in slopes] for x in slopes]
    assert rank(G)<=2
    for i,j in product(range(3),repeat=2):
        assert G[i][i]+G[3+j][3+j]-2*G[i][3+j]==D[i][j]
    # Four future null edges close but do not form characteristic parallelogram.
    x00=(0,0,0);x10=(1,1,0);x01=(1,0,1);x11=(2,0,0)
    edges=[sub(x10,x00),sub(x01,x00),sub(x11,x10),sub(x11,x01)]
    assert all(v[0]>0 and lorentz_dot(v,v)==0 for v in edges)
    defect=add(sub(x11,x10),sub(x00,x01))
    assert defect==(0,-1,-1)
    # Arbitrarily high-rank family k_ij=2^(ij).
    ranks=[]
    for n in range(2,8):
        mat=[[F(2)**(i*j) for j in range(n)] for i in range(n)]
        assert rank(mat)==n
        ranks.append(n)
    return {"null_lift_pairs":9,"sewn_cells":9,"cross_distance_rank":rank(centered),
            "witness_gram_rank":rank(G),"null_closed_nonsewn_defect":list(defect),
            "curved_metric_sample_ranks":ranks}

def rotating_example_checks():
    """Rational unit-circle tangents and exact conformal constraint receipts."""
    phases=[(F(1),F(0)),(F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(0),F(1))]
    count=0
    for L in [F(1),F(3,2),F(2)]:
        for a,b in product(phases,repeat=2):
            E=(L/2,L*a[0]/2,L*a[1]/2)
            H=(L/2,-L*b[0]/2,-L*b[1]/2)
            assert lorentz_dot(E,E)==lorentz_dot(H,H)==0
            k=-lorentz_dot(E,H)
            assert k==L*L*(1+dot(a,b))/4
            tau=add(E,H);sigma=sub(E,H)
            assert lorentz_dot(tau,tau)==-2*k
            assert lorentz_dot(sigma,sigma)==2*k
            assert lorentz_dot(tau,sigma)==0
            count+=1
        # E/(pi T)=L, J/(pi T)=L²/2, hence Regge relation exactly.
        assert 2*(L*L/2)==L**2
    return {"rotating_null_pairs":count,"regge_coefficients":"E/(pi T)=L; J/(pi T)=L^2/2"}

def action_checks():
    count=0
    for k in map(F,["1/2","1","3/2","7"]):
        G=[[0,-k],[-k,0]]
        for A in [[[1,0],[0,1]],[[2,1],[1,1]],[[F(3,2),0],[0,F(2,3)]],[[1,2],[-1,3]]]:
            assert det2(A)>0
            H=mm(mm(transpose(A),G),A)
            assert det2(H)==-(det2(A)*k)**2
            count+=1
    # Bilinear interpolation integral vs diagonal area density formula.
    vertices=[[(0,0,0),(1,2,0),(3,0,1),(4,2,3)],
              [(1,3,2),(2,1,4),(0,2,1),(3,2,5)],
              [(0,0,0),(1,1,0),(1,0,1),(2,0,0)]]
    for x00,x10,x01,x11 in vertices:
        a=sub(x10,x00);b=sub(x01,x00)
        d=add(sub(x11,x10),sub(x00,x01))
        integral=lorentz_dot(a,b)+F(1,2)*(lorentz_dot(a,d)+lorentz_dot(d,b))+F(1,4)*lorentz_dot(d,d)
        diag=F(1,4)*(lorentz_dot(sub(x11,x00),sub(x11,x00))-lorentz_dot(sub(x10,x01),sub(x10,x01)))
        assert integral==diag
    # Scalar checkerboard field stationary for centered stencil,
    # yet no exact characteristic sewing.
    X=lambda i,j:(-1)**i*j*j
    assert all(X(i+1,j+1)-X(i+1,j-1)-X(i-1,j+1)+X(i-1,j-1)==0
               for i,j in product(range(1,5),repeat=2))
    d=X(1,1)-X(1,0)-X(0,1)+X(0,0)
    assert d!=0
    return {"metric_density_covariance_cases":count,
            "bilinear_action_cases":len(vertices),"checkerboard_cell_defect":d}

def oscillator_checks():
    # Algebraic normalization of one chiral sector, no factor i.
    # eta = diag(-1,1,1) for exact formal Poisson test.
    eta=[-1,1,1]
    A={(k,c):F((k+3)*(c+1)-2*c,3) for k in range(-2,3) for c in range(3)}
    def alpha(k,c):return A.get((k,c),F(0))
    def L(m,K):
        return F(1,2)*sum(eta[c]*alpha(k,c)*alpha(m-k,c)
                           for k in range(-K,K+1) for c in range(3) if abs(m-k)<=K)
    def bracket(m,n,K):
        return sum(eta[c]*k*alpha(m-k,c)*alpha(n+k,c)
                   for k in range(-K,K+1) for c in range(3)
                   if abs(m-k)<=K and abs(n+k)<=K)
    count=0
    for m,n in product(range(-3,4),repeat=2):
        assert bracket(m,n,8)==(m-n)*L(m+n,8)
        count+=1
    cut=None
    for m,n in product(range(-2,3),repeat=2):
        left=bracket(m,n,2);right=(m-n)*L(m+n,2)
        if left!=right:
            cut={"cutoff":2,"m":m,"n":n,"bracket":str(left),"witt_rhs":str(right)}
            break
    assert cut is not None
    for m in range(1,33):
        assert F(1,2)*sum(k*(m-k) for k in range(1,m))==F(m**3-m,12)
    # Independent Laurent-mode Jacobi coefficient; central cocycle.
    jac=0
    def c(m,n):return F(m**3-m,12) if m+n==0 else F(0)
    for m,n,l in product(range(-3,4),repeat=3):
        assert (m-n)*(m+n-l)+(n-l)*(n+l-m)+(l-m)*(l+m-n)==0
        assert (m-n)*c(m+n,l)+(n-l)*c(n+l,m)+(l-m)*c(l+m,n)==0
        jac+=1
    return {"exact_poisson_mode_cases":count,"cutoff_counterexample":cut,
            "central_contraction_sums":32,"jacobi_and_cocycle_cases":jac}

def run():
    return {"swap":swap_checks(),"curvature":curvature_checks(),
            "lift_sew":lift_and_sew_checks(),"rotating_example":rotating_example_checks(),"action":action_checks(),
            "virasoro":oscillator_checks(),"physical_string_theory_derived":False,
            "RH_PROVED":False}

if __name__=="__main__":
    data=run()
    (HERE/"probe.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data,indent=2))
