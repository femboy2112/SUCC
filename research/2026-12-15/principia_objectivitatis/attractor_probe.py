"""OB-40--48: exact rooted-tail and phase-tower checks; no selected limit proof."""
from fractions import Fraction as Q
import json
from material_probe import poles, r, tape, solve, energy, K, lock_origin, primary, prime_factors

b=16
C=Q(15,64)
A=Q(41,64)

def tail_interval(n,d):
    low=sum((r(n+j)/b**j for j in range(1,d+1)), Q(0))
    return low,low+Q(1,b**d*(8*(n+d)+1)**2)

def tails(n):
    d=18
    lo,hi=tail_interval(n,d)
    nxt=tail_interval(n+1,d-1)
    assert lo==(r(n+1)+nxt[0])/b and hi==(r(n+1)+nxt[1])/b
    assert 0<lo<hi<Q(1,(8*n+1)**2)
    if n>=2:
        err=Q(2,b-1)+2*C*b/(b-1)**2
        assert 0<=r(n)-C/n**2<=Q(2,n**3)
        assert max(abs(n*n*lo-Q(1,64)),abs(n*n*hi-Q(1,64)))<=err/n
    stages=[(n*n*(r(n+1)+nxt[0])/2**j,n*n*(r(n+1)+nxt[1])/2**j) for j in range(5)]
    assert stages[-1]==(n*n*lo,n*n*hi)
    return dict(n=n,scaled_tail_mid_display=float(n*n*(lo+hi)/2),
                four_halving_cycle_mid_display=[float((l+h)/2) for l,h in stages],
                interval_width_display=float(hi-lo))

def matmul(X,Y):
    return [[sum((a*b for a,b in zip(row,col)),Q(0)) for col in zip(*Y)] for row in X]
def transpose(X):return list(map(list,zip(*X)))

def hessian(N,weighted):
    w=[(n+1)*poles(n+1)[4] if weighted else Q(1) for n in range(N)]
    D=[[Q(b if i==j else -1 if j==i+1 else 0) for j in range(N)] for i in range(N)]
    H=matmul(transpose(D),[[w[i]*a for a in row] for i,row in enumerate(D)])
    G=[[sum((Q(1,b**(2*k-i-j+2))/w[k] for k in range(max(i,j),N)),Q(0))
        for j in range(N)] for i in range(N)]
    I=[[Q(int(i==j)) for j in range(N)] for i in range(N)]
    assert matmul(H,G)==matmul(G,H)==I
    for i in range(N):
        assert solve(H,I[i])==G[i]
    d=[x/G[0][0] for x in G[0]]
    assert d[0]==1
    e=[sum(a*x for a,x in zip(row,d)) for row in D]
    assert sum(wi*ei**2 for wi,ei in zip(w,e))/2==1/(2*G[0][0])
    if not weighted and N>1:
        X=matmul(transpose(D),D);Y=matmul(D,transpose(D))
        assert all(X[i][j]-Y[i][j]==(-1 if i==j==0 else 1 if i==j==N-1 else 0)
                   for i in range(N) for j in range(N))
    return dict(N=N,weighted=weighted,root_compliance_display=float(G[0][0]),
                minimum_unit_boundary_work_display=float(1/(2*G[0][0])))

def J(xs):return energy(xs)/len(xs)**2
def primitive(xs):
    val=J(xs)-J([b*x%1 for x in xs])/b**2
    assert val>=0
    return val

def exact_tower(xs,d):
    N=len(xs);p=[];js=[]
    for k in range(d):
        js.append(J(xs));p.append(primitive(xs))
        xs=[b*x%1 for x in xs]
    end=J(xs)
    assert sum(p)==(1-Q(1,b*b))*sum(js)+Q(1,b*b)*(js[0]-end)
    assert sum(p)>=(1-Q(1,b*b))*d/Q(6*N*N)+Q(1,b*b)*(js[0]-end)
    return p,js

def rational_orbit(x,N,d):
    phases=[]
    for _ in range(N+d):
        phases.append(x);x=b*x%1
    p,js=exact_tower(phases[:N],d)
    for j in range(d):
        assert p[j]==primitive(phases[j:j+N])
        assert abs(p[j]-p[0])<=Q(2*j,3*N)
    return dict(N=N,d=d,J0_display=float(js[0]),stress_display=float(sum(p)),
                density_display=float(sum(p)/d))

def source_towers(B,kind):
    d=B
    u=tape(3*B+1)
    if kind=="rooted-dyadic-injection":
        # Zero origin and exact prefix, every odd primary unchanged.
        # Inject a single dyadic change at m, then resume literal taps.
        s=lock_origin(u,B,3*B-2)
        m=B//2; e=b**m*s
        assert 0<e<Q(1,b**(B-m))
        assert e.denominator>b**(B-m)
        assert (r(m)+e).denominator*r(m).denominator>=e.denominator
        assert (r(m)+e).denominator*(8*m)**4>b**(B-m)
        v=[x+(b**n*s if n>=m else 0) for n,x in enumerate(u)]
        assert v[0]==0 and v[:m]==u[:m]
        assert all(v[n]-b*v[n-1]-r(n)==(e if n==m else 0) for n in range(1,len(v)))
        ps=sorted({p for n in range(1,len(u)) for z in (8*n-7,8*n-4,8*n-3,8*n-2)
                   for p in prime_factors(z) if p>2})
        # Exact dyadic addition implies all odd-primary equality; verify every clock on a fixture.
        assert all((v[n]-u[n]).denominator & ((v[n]-u[n]).denominator-1)==0 for n in range(len(v)))
        if B<=16:
            assert all(primary(v[n],p)==primary(u[n],p) for n in range(len(v)) for p in ps)
        u=v
        work=m*poles(m)[4]*e**2/2
    p=[primitive(u[B+j:2*B+j]) for j in range(d)]
    e0=J(u[B:2*B])
    tau=Q(1,(8*B+1)**2)
    patch=2*tau*(1+Q(1,b))
    # Compare each actual raw window with the unknown completed one using
    # the analytic interval, never a rounded pi value.
    for j,pj in enumerate(p):
        assert abs(pj-p[0])<=Q(2*j,3*B)+2*patch
    result=dict(B=B,kind=kind,J0_display=float(e0),stress_display=float(sum(p)),
                density_display=float(sum(p)/d),per_band_error_bound_display=float(patch))
    if kind=="rooted-dyadic-injection":
        assert all(v>Q(1,8) for v in p)
        result.update(injected_clock=m,work_display=float(work),dyadic_origin_display=float(s),
                      odd_primary_unchanged=True,
                      dyadic_edit_denominator_bits=e.denominator.bit_length(),
                      mutated_tap_denominator_bits=(r(m)+e).denominator.bit_length())
    return result

def reference_grid():
    # Small rational fixture: B=2,d=2, three digits, arbitrary raw offsets.
    B=2;d=2;L=3;M=b**L;offsets=[Q(1,7),Q(2,11),Q(4,13)]
    observed=[]
    for j in range(d):
        direct=sum((primitive([(offsets[i+j]+Q(b**(i+j)*k,M))%1
                              for i in range(B)]) for k in range(M)),Q(0))/M
        q=b**(L-j)
        def mean_J(scale):
            q0=q//scale  # scale=1 or b; q0 is remaining difference mesh
            return Q(1,6*B)+Q(2,B*B*q0*q0)*K(q0*scale*(offsets[j]-offsets[j+1]))
        formula=mean_J(1)-mean_J(b)/b**2
        assert direct==formula
        observed.append(str(direct))
    return dict(B=B,d=d,grid=M,mean_primitive_exact=observed)

def height_control(M,D):
    w=[(n+1)*poles(n+1)[4] for n in range(M)]
    literal=[r(n+1) for n in range(M)]
    bound=Q(1,2*D**2*(8*M)**8)
    checked=0
    for i,a in enumerate(literal):
        for den in range(1,D+1):
            # two nearest fractions of each fixed denominator, including collision
            k=(a*den).numerator//(a*den).denominator
            for num in (k,k+1):
                e=Q(num,den)-a
                if e:
                    assert w[i]*e*e/2>=bound
                    checked+=1
    return dict(M=M,D=D,comparisons=checked,work_floor_exact=str(bound))

def main():
    # Rational non-normal control at exact root with a matching leading tail.
    # Use a simple rational endpoint: t_n=1/[64(n+1)^2], r'_n=b t_(n-1)-t_n.
    # Its complete phases are eventually 0, so a stable reciprocal tail
    # and exact origin are insufficient without literal source contact.
    t=[Q(1,64*(n+1)**2) for n in range(66)]
    u=[Q(0)]
    for n in range(1,len(t)):
        a=b*t[n-1]-t[n];assert a>0
        u.append(b*u[-1]+a)
        assert u[n]+t[n]==b**n*t[0]
    assert all(x%1==0 for x in (u[n]+t[n] for n in range(2,len(t))))
    assert all(primitive(u[B:2*B])>Q(1,8) for B in (8,16,32))
    # A uniform finite grid becomes a coincident cloud under the radix map.
    p,_=exact_tower([Q(i,b) for i in range(b)],8)
    assert p[0]==0 and all(z==(1-Q(1,b*b))/6 for z in p[1:])
    return dict(status="EXACT_FINITE_MODEL_NOT_SELECTED_NORMALITY",
                tails=[tails(n) for n in (1,2,8,64,257,4096,16384)],
                hessians=[hessian(N,w) for N in (3,9,13) for w in (False,True)],
                exact_orbits=[rational_orbit(x,N,d) for x,N,d in ((Q(0),16,16),(Q(1,17),32,32),
                    (Q(3,257),41,23))],
                uniform_finite_grid_primitive=[str(x) for x in p],
                rooted_rational_tail_control=True,
                source_towers=[source_towers(B,kind) for B in (8,16,32,64,97)
                    for kind in ("literal","rooted-dyadic-injection")],
                ensemble_fixture=reference_grid(),
                height_controls=[height_control(M,D) for M,D in ((4,16),(12,32),(23,64))],
                normality_proved=False)
if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))
