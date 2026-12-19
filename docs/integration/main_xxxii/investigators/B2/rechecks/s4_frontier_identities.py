# B2: exact checks of the finite algebraic identities in #970 CO, #971 RP, #972 LR, #973 MR.
# Complex numbers are Gaussian rationals (pairs of Fractions): exact.
from fractions import Fraction as F
import random, itertools
random.seed(7)
class G:
    __slots__=('r','i')
    def __init__(s,r=0,i=0): s.r=F(r); s.i=F(i)
    def __add__(s,o): return G(s.r+o.r,s.i+o.i)
    def __sub__(s,o): return G(s.r-o.r,s.i-o.i)
    def __mul__(s,o):
        if not isinstance(o,G): o=G(o)
        return G(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    __rmul__=__mul__
    def conj(s): return G(s.r,-s.i)
    def abs2(s): return s.r*s.r+s.i*s.i
    def __eq__(s,o): return s.r==o.r and s.i==o.i
def rg(): return G(F(random.randint(-6,6),random.randint(1,4)),F(random.randint(-6,6),random.randint(1,4)))
Z=G(0)
out={}
# ---- CO C3: Fejer energy identity and Cauchy-Schwarz bound, arbitrary complex d_i
ok=True; okcs=True
for trial in range(60):
    B=random.randint(2,12); L=random.randint(1,B)
    d=[rg() for _ in range(B)]
    Ch=lambda h: sum((d[i+h]*d[i].conj() for i in range(B-h)),Z)*F(1,B)
    lhs=F(0)
    for j in range(-(L-1),B):
        s=sum((d[j+k] for k in range(L) if 0<=j+k<B),Z); lhs+=s.abs2()
    rhs=B*(L*Ch(0).r+2*sum((L-h)*Ch(h).r for h in range(1,L)))
    ok&=(lhs==rhs)
    Fv=sum(d,Z)*F(1,2*B)
    bound=(1+F(L-1,B))*(Ch(0).r/L+F(2,L)*sum((1-F(h,L))*Ch(h).r for h in range(1,L)))
    okcs&=(4*Fv.abs2()<=bound)
out['CO_C3_Fejer_identity']=ok; out['CO_C3_CS_bound']=okcs
# ---- generic radial/binary bank: atoms (block b, label beta in Z/2^Q, amplitude)
def windows_energy(atoms,r,q,Dspan):
    # U(r,q)*r*B^2 (unnormalized): sum_a sum_beta |C_{a,r,q,beta}|^2, a over all Z (zero-padded)
    tot=F(0)
    for a in range(-r,Dspan+1):
        bins={}
        for (bb,lab,amp) in atoms:
            if a<=bb<a+r:
                k=lab%(2**q); bins[k]=bins.get(k,Z)+amp
        tot+=sum(v.abs2() for v in bins.values())
    return tot
def U(atoms,r,q,Dspan,B): return windows_energy(atoms,r,q,Dspan)/(r*B*B)
def cross(atoms,r,q,Dspan,B,sib=False):
    tot=F(0)
    for a in range(-r,Dspan+1):
        def binsum(a0,qq):
            bins={}
            for (bb,lab,amp) in atoms:
                if a0<=bb<a0+r:
                    k=lab%(2**qq); bins[k]=bins.get(k,Z)+amp
            return bins
        if not sib:
            X=binsum(a,q); Y=binsum(a+r,q)
            tot+=sum(((X.get(k,Z)*Y.get(k,Z).conj()).r for k in range(2**q)),F(0))
        else:
            X=binsum(a,q+1); Y=binsum(a+r,q+1)
            for k in range(2**q):
                tot+=(X.get(k,Z)*Y.get(k+2**q,Z).conj()+X.get(k+2**q,Z)*Y.get(k,Z).conj()).r
    return tot/(r*B*B)
okU=True; okM=True; okE=True; okTel=True
for trial in range(25):
    Dspan=random.randint(2,7); B=random.randint(3,8); Qd=3
    atoms=[(random.randrange(Dspan),random.randrange(2**Qd),rg()) for _ in range(random.randint(2,10))]
    for r in range(1,5):
        for q in range(0,Qd):
            okU&=(U(atoms,2*r,q,Dspan,B)-U(atoms,r,q,Dspan,B)==cross(atoms,r,q,Dspan,B))
            M=U(atoms,2*r,q,Dspan,B)-U(atoms,r,q,Dspan,B)-U(atoms,2*r,q+1,Dspan,B)+U(atoms,r,q+1,Dspan,B)
            okM&=(M==cross(atoms,r,q,Dspan,B,sib=True))
    # terminal readout: r>=Dspan => 2U(2r,0)-U(r,0) = |S|^2/B^2
    S=sum((am for _,_,am in atoms),Z)
    for r in range(Dspan,Dspan+3):
        okE&=(2*U(atoms,2*r,0,Dspan,B)-U(atoms,r,0,Dspan,B)==S.abs2()/(B*B))
    # telescoping with corners
    r0=1; rs=[r0]
    while rs[-1]<Dspan: rs.append(2*rs[-1])
    J=len(rs)-1; qs=Qd
    Mf=lambda r,q: U(atoms,2*r,q,Dspan,B)-U(atoms,r,q,Dspan,B)-U(atoms,2*r,q+1,Dspan,B)+U(atoms,r,q+1,Dspan,B)
    tel=sum(sum(Mf(rs[j],q) for j in range(J))+2*Mf(rs[J],q) for q in range(qs))
    corners=U(atoms,r0,0,Dspan,B)+(2*U(atoms,2*rs[J],qs,Dspan,B)-U(atoms,rs[J],qs,Dspan,B))-U(atoms,r0,qs,Dspan,B)
    okTel&=(S.abs2()/(B*B)==tel+corners)
out['MR04_U(2r)-U(r)=adjacent_cross']=okU; out['MR04_M(r,q)=sibling_cross']=okM
out['MR04/LR04_terminal_E=2U(2r,0)-U(r,0),r>=D']=okE; out['MR04_telescoping_with_corners']=okTel
# ---- LR-04 G(r)=sum_h (r-h)_+ C(h) and C(r) second difference (generic block vectors)
okG=True
for trial in range(20):
    Dspan=random.randint(1,6); Y=[rg() for _ in range(Dspan)]
    Gr=lambda r: sum((sum((Y[b] for b in range(max(a,0),min(a+r,Dspan))),Z).abs2() for a in range(-r,Dspan+1)),F(0))
    Cfun=lambda h: sum(((Y[b]*Y[b2].conj()).r for b in range(Dspan) for b2 in range(Dspan) if abs(b-b2)==h),F(0))
    for r in range(1,8):
        okG&=(Gr(r)==sum(max(r-h,0)*Cfun(h) for h in range(0,Dspan)))
        okG&=(Cfun(r)==Gr(r+1)-2*Gr(r)+Gr(r-1))
out['LR04_overlap_count_and_second_difference']=okG
# ---- LR-02 projections for small p
def proj_checks(p):
    pts=[(x,y) for x in range(p) for y in range(p)]
    def A(l):  # p x p^2 incidence
        return [[1 if (l[0]*x+l[1]*y)%p==j else 0 for (x,y) in pts] for j in range(p)]
    def mm(X,Y): return [[sum(X[i][k]*Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]
    def tr(X): return [list(r) for r in zip(*X)]
    rows=[(1,1),(1,2),(2,1)] if p>2 else [(1,1),(1,0)]
    l,l2=rows[0],rows[1]
    Al,Al2=A(l),A(l2)
    r1= mm(Al,tr(Al))==[[p if i==j else 0 for j in range(p)] for i in range(p)]
    Pl=[[F(v,p) for v in r] for r in mm(tr(Al),Al)]; Pl2=[[F(v,p) for v in r] for r in mm(tr(Al2),Al2)]
    P0=[[F(1,p*p)]*(p*p) for _ in range(p*p)]
    r2= mm(Pl,Pl2)==P0
    K=[[1-mm(tr(Al),Al)[i][j] for j in range(p*p)] for i in range(p*p)]  # S*S - A*A
    # K = p^2 P0 - p Pl ; eigen: test K^3 relation via minimal polynomial x(x+p)(x-(p^2-p))
    I=[[1 if i==j else 0 for j in range(p*p)] for i in range(p*p)]
    Kp=[[K[i][j]+p*I[i][j] for j in range(p*p)] for i in range(p*p)]
    Km=[[K[i][j]-(p*p-p)*I[i][j] for j in range(p*p)] for i in range(p*p)]
    r3= all(v==0 for row in mm(mm(K,Kp),Km) for v in row)
    # trace check: (p^2-p)*1 + (-p)*(p-1) = 0 => tr K = 0 ; rank of -p eigenspace via trace of K^2
    K2=mm(K,K); trK2=sum(K2[i][i] for i in range(p*p))
    r4= trK2==(p*p-p)**2+p*p*(p-1)
    return r1,r2,r3,r4
out['LR02_proj(AA*=pI,PlPl\'=P0,minpoly,signature trace) p=3,5']=[proj_checks(3),proj_checks(5)]
for k,v in out.items(): print(k,v)
