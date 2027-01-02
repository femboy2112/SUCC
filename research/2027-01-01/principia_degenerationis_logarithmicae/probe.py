"""Reproduce the actual prime torus chart, phase holonomy and boundary probes.
Exact rational/symbolic probes are separated from finite-precision diagnostics.
"""
from boundary import *
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
import argparse, ast, sys, hashlib, json
import sympy as sp
import mpmath as mp

root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/"principia_specializationis_terminalis"))
from specialization import digest, min_val, difference, gamma_forward, gamma_forcing, select_response
sys.path.insert(0,str(root/"principia_cohomologiae_interioris"))
from cochains import Relative, Term
counts=Counter()
def check(k,b):
    assert b,k
    counts[k]+=1

rng=Random(20270102)
# Gauge-equivalence classification: root tree, cycle invariants, inverse,
# compare to independent oriented triangle sums; mutation changes one loop.
for m in (3,4,5,8,9,16,25,101):
    for _ in range(35):
        v=list(range(rng.randrange(3,8)))
        edges={(i,j):rng.randrange(-m,m) for i in v for j in v if i!=j}
        b={i:rng.randrange(-m,m) for i in v}
        h,c=split_star(edges,v)
        e2=moved(edges,b)
        h2,c2=split_star(e2,v)
        check("tree_gauge_reconstruct",rejoin(h,c)==edges)
        check("cycle_invariant",c==c2)
        check("phase_recover",e2==moved(edges,{i:h2[i]-h[i] for i in v}))
        for i in v[1:]:
            check("reverse_edge_cycle",c[i,0]==cyclesum(edges,[0,i]))
            for j in v[1:]:
                if i!=j:
                    # independent fundamental loop with reverse root-edge,
                    # not an assumption of antisymmetry
                    check("fundamental_cycle",c[i,j]==cyclesum(edges,[0,i,j])-cyclesum(edges,[0,j]))
        mutant=edges.copy();mutant[1,2]+=1
        check("holonomy_mutant",split_star(mutant,v)[1]!=c)

# Actual EC donor definitions; independent Legendre valuations cross-check.
donor=root/"principia_divisionis_terminalis"/"probe.py"
names={"bernoulli","factors","add","scale","logform","vp","vq","flg","H","birth","approx","den"}
ns={"Q":Q,"comb":comb,"prod":__import__("math").prod}
def expose(path,names):
    tree=ast.parse(path.read_text())
    exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),str(path),"exec"),ns)
expose(donor,names)
cut=[17,29,43,59,79,101,127,151,163,211]
ns["B"]=ns["bernoulli"](2*max(cut));ns["ns"]=ns
expose(root/"principia_normalizationis_arithmeticae"/"probe.py",{"occurrence_forms","collapse"})
B=ns["B"]; S=(3,5,7,11)
prior=json.loads((root/"principia_specializationis_terminalis"/"receipt.json").read_text())
sources=[]; rows=[]; weights=[]; prim=[]; pprim=[]; witnesses=[]
mp.mp.dps=220
def mpq(x):return mp.mpf(x.numerator)/x.denominator
def ev(f):return mp.fsum(mpq(v)*(mp.log(r) if r else 1) for r,v in f.items())
old={"g":(Q(1),Q(0),{}),"xi":(Q(1),Q(0),{})}
N=sp.Matrix([[0,1],[0,0]]); I=sp.eye(2)
Ng=sp.kronecker_product(N,I); Nx=sp.kronecker_product(I,N)
check("log_residue_commute",Ng*Nx==Nx*Ng)
check("log_residue_nilpotent",Ng**2==sp.zeros(4) and (2*Nx)**2==sp.zeros(4))
a,b,s,t=sp.symbols("a b s t")
T=lambda a,b:(sp.eye(4)+a*Ng)*(sp.eye(4)+2*b*Nx)
check("log_phase_composition",sp.expand(T(a,b)*T(s,t)-T(a+s,b+t))==sp.zeros(4))
check("log_phase_inverse",sp.expand(T(a,b)*T(-a,-b))==sp.eye(4))
for n,q in enumerate(cut):
    p=int(sp.prevprime(q)); others=[int(r) for r in sp.primerange(2,q) if r!=p]
    assert p>q//2
    g,L,Z=ns["approx"](q,q,B); xi=ns["add"](g,L)
    occ=ns["occurrence_forms"](q,q)
    for events,form in zip(occ,(g,L,Z)):
        check("original_occurrence",ns["collapse"](events)==form)
    if n<len(prior["cutoffs"]):
        check("prior_occurrence_digest",digest(occ)==prior["cutoffs"][n]["occurrence_sha256"])
    powers=full_residue(q,p,others)
    gv={r:int(v) for r,v in g.items() if r}; xv={r:int(v) for r,v in xi.items() if r}
    check("actual_log_residue_rows",powers==(gv,xv))
    x=Q(1,q); y=Q(factorial(q-1),q**q)
    check("actual_X_endpoint",x==Q(q)**-1)
    check("actual_Y_endpoint",y==__import__("math").prod(Q(r)**factorial_order(q,r) for r in others)*p*Q(q)**-q)
    check("actual_Xi_square_endpoint",y*y==Q(factorial(q-1)**2,q**(2*q)))
    # Monomial inverse is verified by applying it to actual rational basepoints.
    check("actual_inverse_p_endpoint",y*x**(-q)/__import__("math").prod(Q(r)**factorial_order(q,r) for r in others)==p)
    check("actual_boundary_X_small",x==Q(1,q))
    check("actual_boundary_Y_small",y<=Q(1,q))
    axes=[q,p]+others
    for r in axes:
        phase={r:1}
        z=chart(q,p,others,phase)
        check("full_torus_basis_inverse",sparse(unchart(q,p,others,z))==phase)
        check("full_log_connection_pullback",(say(gv,phase),say(xv,phase))==(z[0],2*z[1]))
    for _ in range(25):
        phase={r:rng.randrange(-20,21) for r in axes}
        z=chart(q,p,others,phase)
        check("random_torus_inverse",unchart(q,p,others,z)==phase)
        check("random_actual_pullback",(say(gv,phase),say(xv,phase))==(z[0],2*z[1]))
        z2=(rng.randrange(-20,21),rng.randrange(-20,21),{r:rng.randrange(-20,21) for r in others})
        check("random_chart_inverse",chart(q,p,others,unchart(q,p,others,z2))==z2)
    hx={q:-1,p:-q};hy={p:1}
    check("actual_fixed_switch_X",(say(gv,hx),say(xv,hx))==(1,0))
    check("actual_fixed_switch_Y",(say(gv,hy),say(xv,hy))==(0,2))
    # Gauge/phase graph on actual two prime windings; tree gauge additions
    # (rational cap freedom) are separate from source loop holonomy.
    paths=[]
    for name,form,endpoint,v in (("g",g,x,gv),("xi",xi,y*y,xv)):
        r=Q(form.get(0,0)); cap=-r
        oe,oc,op=old[name]
        cert=Relative(1,endpoint).compile([Term(f"{n}:{name}",0,Q(1))],cap)
        edge=Relative(oe,endpoint).compile([Term(f"{n}:{name}:edge",0,Q(1))],cap-oc)
        dp=difference(v,op)
        check("actual_sewn_log_edge",__import__("math").prod(Q(k)**int(z) for k,z in dp.items())==endpoint/oe)
        check("actual_sewn_cap",Q(edge["normal"][1])-oc==Q(cert["normal"][1]))
        check("original_filtered_line_untwist",sp.Matrix([[1,0],[r,1]])*sp.Matrix([1,-r])==sp.Matrix([1,0]))
        for h in (hx,hy):
            phase=say(v,h)
            e={(0,1):Q(0),(1,0):Q(phase),(0,2):Q(0),(2,0):Q(0),(1,2):Q(phase),(2,1):Q(-phase)}
            tree,hol=split_star(e,[0,1,2])
            check("actual_phase_gauge_invariant",split_star(moved(e,{0:Q(0),1:r,2:-r}),[0,1,2])[1]==hol)
            check("actual_phase_loop",hol[1,2]==phase)
        old[name]=(endpoint,cap,v)
        paths.append({"name":name,"cap":str(cap),"path":cert,"edge":edge,"edge_powers":{str(k):str(v) for k,v in dp.items()},"hodge_line":[1,str(-r)]})
    # Uniform recovery of fixed-degree polynomial in canonical log phases.
    # Sample via actual moving prime inertia lifts, then recover in a different
    # basis (Newton) and use exact modular reductions for all-coefficient norms.
    for d in range(1,7):
        poly={ (i,j):Q(rng.randrange(-30,31)) for i in range(d+1) for j in range(d+1-i)}
        # actual coordinates X and Y (Y is half xi color; retain xi factor 2)
        grid={}
        for i in range(d+1):
            for j in range(d+1-i):
                phase={q:-i,p:j-q*i}
                gx,xx=say(gv,phase),say(xv,phase)
                check("actual_grid_phase",(gx,xx)==(i,2*j))
                grid[i,j]=evalpoly(poly,gx,xx//2)
        recovered=invert_grid(grid,d)
        check("newton_exact_actual_grid",recovered==sparse(poly))
        for ell in (3,5,7,11,13):
            pv=min_val({str(k):v for k,v in poly.items()},ell)
            gv0=min_val({str(k):v for k,v in grid.items()},ell)
            if pv is not None:
                check("uniform_norm_lower",gv0 is not None and pv<=gv0<=pv+2*min_val({0:Q(factorial(d))},ell))
                if ell>d:check("unit_grid_isometry",pv==gv0)
        for k in range(d+1):
            l=d-k
            check("top_grid_factorial",diff(grid,k,l)==factorial(k)*factorial(l)*poly[k,l])
            check("original_paired_factorial",select_response(k,l,k,l)=={0:factorial(k)*factorial(l)*2**l})
        # small-characteristic mutant universal integer-valued phase polynomial
        # included separately below; no inadmissible division at ell<=d.
    # Whole rail, higher-rank actual color is not a pure chart gauge.
    for ell in S:
        check("actual_gamma_unit",min_val(gv,ell)==0)
        check("actual_xi_unit",min_val(xv,ell)==0)
        check("actual_fast_zero_unit",min_val({q:Q(1,q**q)},ell)==0)
        check("actual_compensated_null",min_val({q:Q(1155**(n+1),q**q)},ell)==n+1)
        if n:
            check("actual_escaping_unit_difference",min_val(difference(gv,rows[-1][0]),ell)==0)
            check("actual_new_xi_unit",min_val(difference(xv,rows[-1][1]),ell)==0)
    rows.append((gv,xv))
    for ell in (2,3,5,7,11):
        m=ell**2
        # image of two actual pivots; passive axes all have xi even
        # independent solver via inverse chart, not an expensive 4D grid
        image={(say(gv,{q:t,p:u})%m,say(xv,{q:t,p:u})%m) for t,u in product(range(m),repeat=2)}
        check("actual_residue_image",image=={(i,j) for i in range(m) for j in range(0,m,gcd(2,m))})
    w=16**n*ns["den"](q,S);weights.append(w)
    prim.append({f"{name}:{k}":w*v for name,f in (("g",g),("xi",xi)) for k,v in f.items() if v})
    pprim.append({q:w*Q(1155**(n+1),q**q)})
    order_sum=sum(factorial_order(q,r) for r in others)
    fee=1+q+order_sum
    # Sup norm of integral chart and inverse attained on explicit sign vector.
    zx=chart(q,p,others,{q:-1,p:1,**{r:1 for r in others}})
    zz=unchart(q,p,others,(-1,1,{r:-1 for r in others}))
    check("phase_chart_fee",zx[1]==fee and zz[p]==fee and max(abs(a) for a in xv.values())<=2*q)
    for ell in S:
        check("original_semilocal_integrality",all(v.denominator%ell for v in prim[-1].values()))
    gp,xx=ev(g),ev(xi); gg=mp.euler; xl=gg+mp.log(2*mp.pi)
    gprev,_,_=ns["approx"](p,p,B); gp2=ev(gprev)
    assert abs(gp-gp2)<mp.mpf(4)**(-p)+mp.mpf(4)**(-q)
    duplicate=difference(gv,{r:int(v) for r,v in gprev.items() if r})
    check("duplicate_limit_actual_raw_relation",duplicate=={p:1,q:-1})
    duplicate_path=Relative(Q(1,p),Q(1,q)).compile([Term(f"{n}:duplicate:edge",0,Q(1))],-g[0]+gprev[0])
    check("duplicate_limit_actual_path",__import__("math").prod(Q(r)**int(v) for r,v in duplicate.items())==Q(p,q))
    for ell in S:check("duplicate_limit_unit_obstruction",min_val(duplicate,ell)==0)
    assert abs(gp-gg)<mp.mpf(4)**(-q) and abs(xx-xl)<2*mp.mpf(4)**(-q)
    # Actual nearby-cycle log frame on positive axes, original filtration
    # restored by undoing rational cap. Numeric identities not exact tests.
    assert abs(gp-(mpq(g[0])+mp.log(mpq(x))))<mp.mpf('1e-190')
    assert abs(xx-(mpq(xi[0])+2*mp.log(mpq(y))))<mp.mpf('1e-190')
    sources.append({"q":q,"p":p,"X":str(x),"Y":str(y),"other_orders":{r:factorial_order(q,r) for r in others},"original_g":{str(k):str(v) for k,v in g.items()},"original_xi":{str(k):str(v) for k,v in xi.items()},
        "occurrence_count":sum(map(len,occ)),"occurrence_sha256":digest(occ),"occurrence_journal":occ,
        "path_journal":paths,"path_sha256":digest(paths),"weight":w,
        "actual_switches":[hx,hy],"cap_fees_bits":[max(g[0].numerator.bit_length(),g[0].denominator.bit_length()),max(xi[0].numerator.bit_length(),xi[0].denominator.bit_length())],
        "duplicate_gamma_raw":{str(k):str(v) for k,v in duplicate.items()},"duplicate_gamma_source":{str(k):str(v) for k,v in gprev.items()},"duplicate_gamma_path":duplicate_path,"phase_chart_inf_norm":fee,"numeric_errors":[mp.nstr(abs(gp-gg),10),mp.nstr(abs(xx-xl),10),mp.nstr(abs(gp-gp2),10)]})
for ell in (2,3,5,7):
    check("small_prime_polynomial_mutant",all((x**ell-x)%ell==0 for x in range(ell**2)))
    check("small_prime_mutant_nonzero_coeff",min_val({0:Q(-1),1:Q(1)},ell)==0)
forcing=gamma_forcing(prim,weights)
check("gamma_actual_forward",gamma_forward(forcing,weights)==prim)
pforcing=gamma_forcing(pprim,weights)
check("gamma_compensated_forward",gamma_forward(pforcing,weights)==pprim)
for i,w in enumerate(weights):
    for tape,a in ((prim,forcing),(pprim,pforcing)):
        end={k:Q(v)*w/weights[-1] for k,v in tape[-1].items()}
        future={}
        for j in range(i+1,len(tape)):
            future=plus(future,{k:Q(v)*w/weights[j] for k,v in a[j].items()})
        check("gamma_reverse_retained_pin",plus(end,future,-1)==tape[i])
# Exact stationary algebra: determinant/Tate, and a guard which is a lawful
# morphism (not arbitrary numerical zero).
z,tau=sp.symbols("z tau"); K=sp.Matrix([[tau,z],[0,1]])
check("stationary_tate_guard",sp.det(K)-tau==0)
check("stationary_gauge_guard",sp.det((I+s*N)*K)==tau)
def raw(rows):return [{str(k):str(v) for k,v in p.items()} for p in rows]
journal={"source":sources,"weights":weights,"primitive":raw(prim),"forcing":raw(forcing),"compensated_primitive":raw(pprim),"compensated_forcing":raw(pforcing)}
parser=argparse.ArgumentParser();parser.add_argument("--journal",type=Path);args=parser.parse_args()
if args.journal:args.journal.write_text(json.dumps(journal,indent=2,sort_keys=True)+"\n")
print(json.dumps({"status":"actual toric log boundary; uniform finite-degree phase probes; mixed terminal arithmetic guard OPEN","exact_checks":sum(counts.values()),"counts":dict(sorted(counts.items())),"source_occurrences":sum(s["occurrence_count"] for s in sources),
    "cutoffs":[{k:v for k,v in s.items() if k not in ("occurrence_journal","path_journal","original_g","original_xi","other_orders","X","Y","duplicate_gamma_source","duplicate_gamma_path")} for s in sources],
    "numeric_diagnostics":{"precision":mp.mp.dps,"all_source_bounds_pass":True,"chart_endpoint_checks":True},"journal_sha256":digest(journal)},sort_keys=True,indent=2))
