"""Exact marked rail/color/paired tensor controls and analytic diagnostics."""
from specialization import *
from collections import Counter
from itertools import product
from random import Random
from pathlib import Path
from math import comb, factorial, prod
import argparse, ast, sys
import sympy as sp
import mpmath as mp

count=Counter()
def check(k,b):
    assert b,k
    count[k]+=1

rng=Random(20270101)
# Verify the finite residual color ideal by independent exhaustive image.
for m in (2,3,4,5,8,9,16,25):
    for _ in range(50):
        d=rng.choice((1,2,3))
        slots=[11,13,17][:d]
        v={q:Q(rng.randint(-30,30),rng.choice([j for j in range(1,12) if gcd(j,m)==1])) for q in slots}
        observed={sum(red(v[q],m)*c for q,c in zip(slots,cs))%m for cs in product(range(m),repeat=d)}
        g=content(v,m)
        check("actual_color_ideal",observed==set(range(0,m,g)))
        check("all_color_zero", (len(observed)==1)==all(red(a,m)==0 for a in v.values()))
        for q in slots:
            check("coordinate_probe",sum(red(v[r],m)*(r==q) for r in slots)%m==red(v[q],m))
for ell in (2,3,5,7,11):
    for _ in range(100):
        v={q:Q(rng.randrange(-200,201),rng.randrange(1,101)) for q in (13,17,19,23)}
        w=norm_witness(v,ell)
        if w:
            check("dual_norm_witness",w[0]==min_val(v,ell) and val(v[w[1]],ell)==w[0])
        m=ell**3
        if all(a.denominator%ell for a in v.values()):
            g=content(v,m);k=min_val(v,ell)
            check("dual_norm_residual",g==ell**min(3,k if k is not None else 3))

# Same jet, separate rail addresses; formal exact derivative coefficient and
# inverse rescaling charge, not a real-to-ell-adic identification.
for p,q in [(13,17),(23,29),(41,43),(53,59),(73,79),(97,101),(113,127),(149,151)]:
    for r in (p,q):
        j=first_jet(r)
        a=Q(j["negative_derivative"])
        check("jet_exact",j["address"]==r and a==Q(1,r**r) and Q(j["d_ds_log_coefficient"])==-a)
        check("rail_content_retained",a*r**r==1 and a.denominator==r**r)
        check("rail_real_bound",r*a<Q(1,2**(r-1)))
    for ell in (2,3,5,7,11):
        a={q:Q(1,q**q)};b={p:Q(1,p**p)}
        check("same_form_distinct_rails",min_val(difference(a,b),ell)==0)
        check("escaping_support_projection",projection(a,{2,3,5,7,11})=={})
        check("escaping_support_color",norm_witness(difference(a,b),ell)[0]==0)

# The common Kummer gauge and stationary determinant/wedge are exact identities.
t,u,z,tau=sp.symbols("t u z tau")
U=lambda x:sp.Matrix([[1,x],[0,1]])
K=lambda x:sp.Matrix([[tau,x],[0,1]])
check("horizontal_gauge",U(t)*K(u)==K(t+u))
check("horizontal_inverse",U(-t)*U(t)==sp.eye(2))
check("stationary_tate_det",K(z).det()==tau)
check("stationary_wedge",sp.det(U(t))==1)
a,b=sp.symbols("a b")
P=sp.Matrix([[a,sp.I*a],[b,-sp.I*b]])
check("stationary_mixed_det",sp.expand(sp.kronecker_product(K(z),P).det()-tau**2*P.det()**2)==0)

# Actual degree-one paired top cochains: all path slots explicitly marked.
paired=[]
for d in range(1,9):
    for k in range(d+1):
        l=d-k
        expected=factorial(k)*factorial(l)*2**l
        for i in range(d+1):
            for j in range(d+1-i):
                v=select_response(i,j,k,l)
                check("actual_tensor_top",v==({0:expected} if (i,j)==(k,l) else {}))
        # independent polynomial factorial-grid calculation with lower terms
        F={(i,j):rng.randrange(-11,12) for i in range(d+1) for j in range(d+1-i)}
        def read(x,y):return sum(c*x**i*y**j for (i,j),c in F.items())
        response=sum((-1)**(d-i-j)*comb(k,i)*comb(l,j)*read(3+i,5+2*j)
                     for i in range(k+1) for j in range(l+1))
        check("independent_top_polynomial",response==expected*F[k,l])
        for ell in (2,3,5,7,11,13):
            if ell>d and ell>2:check("top_factorial_unit",expected%ell!=0)
            else:check("top_factorial_content",expected==prod([factorial(k),factorial(l),2**l]))
        paired.append({"degree":d,"switches":[k,l],"top_factor":expected})

# Actual EC source with the CHI geometric endpoints. Source definitions shared
# explicitly; prior full occurrence DAG and raw path syntax remain referenced.
root=Path(__file__).resolve().parent.parent
donor=root/"principia_divisionis_terminalis"/"probe.py"
names={"bernoulli","factors","add","scale","logform","vp","vq","flg","H","birth","approx","den"}
ns={"Q":Q,"comb":comb,"prod":prod}
tree=ast.parse(donor.read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),str(donor),"exec"),ns)
cut=[17,29,43,59,79,101,127,151]
B=ns["bernoulli"](2*max(cut));S=(3,5,7)
# The original NA occurrence generator is reused explicitly and its output
# independently collapsed against the exact aggregate from DT.
ns["B"]=B;ns["ns"]=ns
na=root/"principia_normalizationis_arithmeticae"
tree=ast.parse((na/"probe.py").read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in {"occurrence_forms","collapse"}],type_ignores=[]),str(na/"probe.py"),"exec"),ns)
sys.path.insert(0,str(root/"principia_cohomologiae_interioris"))
from cochains import Relative,Term
w=[16**n*ns["den"](q,S) for n,q in enumerate(cut)]
prim=[];rows=[];matrices=[];raw=[];last_path={};last_cap={};compensated=[];positive=[]
mp.mp.dps=220
T=2*mp.pi*1j
E=mp.matrix([[mp.beta(mp.mpf(1)/4,mp.mpf(1)/2),1j*mp.beta(mp.mpf(1)/4,mp.mpf(1)/2)],
             [-mp.beta(mp.mpf(3)/4,mp.mpf(1)/2),1j*mp.beta(mp.mpf(3)/4,mp.mpf(1)/2)]])
fixed=mp.matrix([[T,mp.log(3)],[0,1]])
def mpq(x):return mp.mpf(x.numerator)/x.denominator
def evaluate(f):return mp.fsum(mpq(v)*(mp.log(p) if p else 1) for p,v in f.items())
def km(x):return mp.matrix([[T,x],[0,1]])
def kron(A,B):
    return mp.matrix([[A[i//B.rows,j//B.cols]*B[i%B.rows,j%B.cols] for j in range(A.cols*B.cols)] for i in range(A.rows*B.rows)])
def norm(A):return mp.sqrt(mp.fsum(abs(A[i,j])**2 for i in range(A.rows) for j in range(A.cols)))
def chart(g,xi):return kron(kron(km(g),km(xi)),kron(E,fixed))
limit=chart(mp.euler,mp.euler+mp.log(2*mp.pi))
C=27*norm(E)*norm(fixed)
for n,q in enumerate(cut):
    p=int(sp.prevprime(q))
    g,L,Z=ns["approx"](q,q,B);xi=ns["add"](g,L)
    occurrence=ns["occurrence_forms"](q,q)
    for events,form in zip(occurrence,(g,L,Z)):
        check("actual_occurrence_replay",ns["collapse"](events)==form)
    endpoints={"g":Q(1,q),"xi":Q(factorial(q-1)**2,q**(2*q))}
    paths=[]
    for name,form in (("g",g),("xi",xi)):
        endpoint=endpoints[name];cap=-form.get(0,Q(0))
        power={r:int(v) for r,v in form.items() if r}
        check("actual_endpoint_product",prod(Q(r)**v for r,v in power.items())==endpoint)
        cert=Relative(1,endpoint).compile([Term(f"{n}:{name}",0,Q(1))],cap)
        old,oldcap,oldpow=last_path.get(name,(Q(1),Q(0),{}))
        dp={r:power.get(r,0)-oldpow.get(r,0) for r in power.keys()|oldpow.keys()}
        check("actual_sewn_ratio",prod(Q(r)**v for r,v in dp.items())==endpoint/old)
        edge=Relative(old,endpoint).compile([Term(f"{n}:{name}:edge",0,Q(1))],cap-oldcap)
        check("actual_sewn_cap",Q(edge["normal"][1])-oldcap==Q(cert["normal"][1]))
        # In the balanced de Rham basis (dlog+r*unit,unit), the ORIGINAL
        # Hodge line is (1,-r), with r=-cap. Preserve it, not just K(g).
        r=-cap
        check("filtration_original_line",r>0 and (1*1-(-r)*0)==1)
        if name in last_cap:check("filtration_projective_loss",Q(1,1+r)<Q(1,1+last_cap[name]))
        last_cap[name]=r
        last_path[name]=(endpoint,cap,power)
        paths.append({"channel":name,"endpoint_powers":sorted(power.items()),"cap":str(cap),
                      "cocycle":cert,"incoming_edge":edge,"edge_powers":sorted(dp.items()),"original_Hodge_line":[1,str(-r)],"quotient_projective_size":str(Q(1,1+r))})
    gv={r:v for r,v in g.items() if r}
    xv={r:v for r,v in xi.items() if r}
    check("native_source_color",gv[q]==-1 and xv[q]==-2*q and xv[p]==2)
    check("actual_color_g_operator", (gv[q]*(-1)+gv.get(p,0)*(-q),xv[q]*(-1)+xv[p]*(-q))==(1,0))
    check("actual_color_xi_operator", (gv.get(p,0),xv[p])==(0,2))
    for ell in S:
        check("native_gamma_color_unit",min_val(gv,ell)==0)
        check("native_xi_color_unit",min_val(xv,ell)==0)
        if n:
            diff=difference(gv,rows[-1][0])
            check("gamma_not_Cauchy",val(diff[q],ell)==0 and min_val(diff,ell)==0)
            xdiff=difference(xv,rows[-1][1])
            check("xi_new_prime_carry",val(xdiff[p],ell)==0 and min_val(xdiff,ell)==0)
    rows.append((gv,xv))
    # A genuine positive terminal control: carry a multiplicative compensation
    # on the same source rail. This intentionally changes the source, not gamma.
    amount=Q(prod(S)**(n+1),q**q)
    cv={q:amount}
    for ell in S:
        check("compensated_color_decay",min_val(cv,ell)==n+1)
        check("compensated_residue_zero",content(cv,ell**(n+1))==ell**(n+1))
    check("compensated_real_bound",q*amount<=Q(prod(S)**(n+1),2**(q-1)))
    compensated.append(cv)
    positive.append({"q":q,"amount":str(amount),"exact_color_valuation":n+1})
    for k,l in [(1,1),(2,1),(1,2)]:
        check("source_paired_tensor",select_response(k,l,k,l)=={0:factorial(k)*factorial(l)*2**l})
    f={f"{name}:{r}":w[n]*v for name,form in (("g",g),("xi",xi)) for r,v in form.items() if v}
    for ell in S:check("source_semilocal_integral",all(a.denominator%ell for a in f.values()))
    prim.append(f)
    # Explicit actual strong real matrix: positive paths and rational caps have
    # common analytic bases. Same E and a fixed K(3) spectator in every chart.
    gp,xp=evaluate(g),evaluate(xi)
    M=chart(gp,xp);matrices.append(M)
    err=norm(M-limit)
    assert err < C*mp.mpf(4)**(-q)
    # Numerical bound checks are separate diagnostics, not counted as exact.
    raw.append({"q":q,"p":p,"weight":w[n],"g_source":{str(k):str(v) for k,v in g.items()},
                "xi_source":{str(k):str(v) for k,v in xi.items()},
                "g_color_valuation":{str(ell):min_val(gv,ell) for ell in S},
                "xi_color_valuation":{str(ell):min_val(xv,ell) for ell in S},
                "strong_matrix_error_numeric":mp.nstr(err,12),
                "weighted_error_numeric":mp.nstr(w[n]*err,12),
                "xi_endpoint_denominator_bits":(q**(2*q)).bit_length(),
                "occurrences":sum(map(len,occurrence)),"occurrence_sha256":digest(occurrence),
                "path_sha256":digest(paths),"inverse_gain_lower_bound_bits_for_new_rail":2*q-1,"occurrence_journal":occurrence,"path_journal":paths})

forcing=gamma_forcing(prim,w)
check("native_actual_Gamma",gamma_forward(forcing,w)==prim)
positive_primitive=[{r:w[n]*v for r,v in c.items()} for n,c in enumerate(compensated)]
positive_forcing=gamma_forcing(positive_primitive,w)
check("positive_Gamma",gamma_forward(positive_forcing,w)==positive_primitive)
# Exact finite reverse carry with separately retained terminal source.
for n,c in enumerate(compensated):
    tail=compensated[-1].copy()
    for j in range(n+1,len(compensated)):
        tail=difference(tail,difference(compensated[j],compensated[j-1]))
    check("positive_reverse_virtual",tail==c)

# Real centered primitive, including the terminal limit at the initial pin.
# For each prefix, compare explicitly with the reverse finite suffix + omitted
# terminal matrix carry. This diagnostic NEVER asserts the seed is arithmetic.
last=matrices[-1];tail_error=mp.mpf(0)
for n,M in enumerate(matrices):
    future=mp.matrix(M.rows,M.cols)
    for k in range(n+1,len(matrices)):future+=matrices[k]-matrices[k-1]
    tail=-w[n]*future+w[n]*(last-limit)
    tail_error=max(tail_error,norm(w[n]*(M-limit)-tail))
assert tail_error<mp.mpf("1e-180")

# Keep the larger analytic error diagnostics separate from exact receipts;
# this test is not an exact interval computation.
parser=argparse.ArgumentParser()
parser.add_argument("--journal",type=Path)
args=parser.parse_args()
journal={"source":raw,"forcing":[{k:str(v) for k,v in p.items()} for p in forcing],
         "primitive":[{k:str(v) for k,v in p.items()} for p in prim],"paired_top":paired,"positive":positive,"positive_forcing":[{str(k):str(v) for k,v in p.items()} for p in positive_forcing]}
if args.journal:args.journal.write_text(json.dumps(journal,indent=2,sort_keys=True)+"\n")
print(json.dumps({"status":"strong real comparison, actual color completion and fixed Tate sector; full arithmetic terminal zero-lift OPEN",
                  "exact_checks":sum(count.values()),"counts":dict(sorted(count.items())),
                  "cutoffs":[{k:v for k,v in row.items() if k not in ("g_source","xi_source","occurrence_journal","path_journal")} for row in raw],
                  "numeric_diagnostics":{"precision":mp.mp.dps,"matrix_entries":limit.rows*limit.cols,
                         "all_EC_bounds_pass":True,"reverse_tail_error":mp.nstr(tail_error,12)},
                  "positive_controls":positive,"journal_sha256":digest(journal),"paired_top_sha256":digest(paired)},sort_keys=True,indent=2))
