"""Exact source/relative/finite-residue probes; analytic values diagnostics only."""
from cochains import *
from collections import Counter
from itertools import product
from random import Random
from pathlib import Path
from math import comb, factorial
import argparse, ast, sys
import sympy as sp
import mpmath as mp

counts=Counter()
def check(label,condition):
    assert condition,label
    counts[label]+=1

rng=Random(20270102)
for _ in range(200):
    a,b=[Q(rng.randint(1,9),rng.randint(1,8)) for _ in range(2)]
    P=Relative(a,b)
    terms=[Term(str(j),rng.randrange(-5,6),Q(rng.randint(-8,8),rng.randint(1,9))) for j in range(14)]
    c=Q(rng.randint(-20,20),rng.randint(1,9))
    r=P.compile(terms,c)
    raw={}
    for t in terms:raw[t.exponent]=raw.get(t.exponent,Q(0))+t.coeff
    rec,cap=P.reconstruct(r)
    check("relative_reconstruct",{k:v for k,v in raw.items() if v}=={k:v for k,v in rec.items() if v} and cap==c)
    # independent direct monomial path pairing
    expected=sum((v*(b**j-a**j)/j for j,v in raw.items() if j),Q(0))-c
    check("relative_normal",list(map(Q,r["normal"]))==[raw.get(0,0),expected])
    check("receipt",P.check(terms,c,r))
    for field in ("endpoints","terms","cap","primitive","primitive_endpoint","normal","sha256"):
        check("receipt_mutation",not P.check(terms,c,{**r,field:None}))
    j=rng.choice([-5,-3,-2,-1,1,2,3,5]);f=Q(rng.randint(-8,8),rng.randint(1,8))
    check("relative_exact_move",P.compile(terms+[Term("extra",j,j*f)],c+f*P.endpoint(j))["normal"]==r["normal"])
    # Reverse orientation: cap changes sign while the residue charge is the same
    # differential. Reversed path sign is accounted for by exchanged endpoints.
    rev=Relative(b,a).compile(terms,-c)
    check("relative_reverse",Q(rev["normal"][0])==Q(r["normal"][0]) and Q(rev["normal"][1])==-Q(r["normal"][1]))
    mid=Q(rng.randint(1,9),rng.randint(1,8));c1=Q(rng.randrange(-5,6))
    left=Relative(a,mid).compile(terms,c1);right=Relative(mid,b).compile(terms,c-c1)
    check("relative_sew",Q(left["normal"][1])+Q(right["normal"][1])==Q(r["normal"][1]))

torsion=[]
for l in (2,3,5,7,11):
    P=Relative(1,1+l)
    j=l*l
    # q congruent 1 mod l^2 supplies an l^2-torsion class. Use q=1+l^2
    P=Relative(1,1+j)
    cap=P.endpoint(j)/j
    r=P.compile([Term("unit",j,Q(1))],cap)
    check("torsion_local_input",locally_integral(cap,l))
    check("torsion_exact_order",P.torsion_order(r,l)==j)
    check("torsion_not_integrally_exact",not locally_integral(Q(r["primitive"][0][1]),l))
    check("torsion_cap_mutation",P.torsion_order(P.compile([Term("unit",j,Q(1))],cap+1),l) is None)
    torsion.append({"prime":l,"endpoint":1+j,"exponent":j,"exact_order":j})

# A full modular endpoint-constrained solve, including nonunit exponents and
# composite moduli. Independent brute force enumerates all exact preimages.
for m in (2,3,4,5,6,8,9,10,12):
    for _ in range(35):
        units=[i for i in range(1,m+1) if gcd(i,m)==1]
        P=Relative(rng.choice(units),rng.choice(units))
        exponents=rng.sample([-4,-3,-2,-1,1,2,3,4],rng.choice([1,2,3]))
        ends=[red(P.endpoint(j),m) for j in exponents]
        fibers=Counter()
        for v in product(range(m),repeat=len(exponents)):
            vals=tuple(j*a%m for j,a in zip(exponents,v))
            cap=sum(e*a for e,a in zip(ends,v))%m
            fibers[vals,cap]+=1
        # Distinct arbitrary input and all realized fibers for small moduli.
        cases=list(fibers) if m<=5 else rng.sample(list(fibers),min(35,len(fibers)))
        cases+= [(tuple(rng.randrange(m) for j in exponents),rng.randrange(m)) for k in range(25)]
        for vals,cap in cases:
            sol=P.mod_fiber(exponents,vals,cap,m)
            count=fibers[vals,cap]
            check("modular_exact_fiber_count",(sol["count"] if sol else 0)==count)
            if sol:
                w=sol["witness"]
                check("modular_exact_witness",tuple(j*a%m for j,a in zip(exponents,w))==vals and sum(e*a for e,a in zip(ends,w))%m==cap)

# Elliptic two-chart differential: y^2=x^3-x; f=2y/x.
x,y=sp.symbols("x y")
raw=sp.diff(2*y/x,x)+sp.diff(2*y/x,y)*(3*x*x-1)/(2*y)
numer=sp.together(raw-(x+1/x)/y).as_numer_denom()[0]
check("elliptic_cech",sp.rem(numer,y*y-x**3+x,y)==0)
check("elliptic_cech_mutant",sp.rem(sp.together(raw-(x-1/x)/y).as_numer_denom()[0],y*y-x**3+x,y)!=0)
a,b,tau,l=sp.symbols("a b tau l")
P=sp.Matrix([[a,sp.I*a],[b,-sp.I*b]])
K=sp.Matrix([[tau,l],[0,1]])
Pmix=sp.kronecker_product(K,P)
check("elliptic_det",sp.expand(P.det()+2*sp.I*a*b)==0)
check("mixed_det",sp.expand(Pmix.det()-tau**2*P.det()**2)==0)
check("mixed_upper_block",Pmix[:2,2:]==l*P)
check("mixed_lower_block",Pmix[2:,2:]==P)
# Exact relation using A*B=2i*tau; proven in README by beta identity.
check("elliptic_tate_relation",sp.expand(P.det()).subs(a*b,2*sp.I*tau)==4*tau)
check("mixed_trace_baseline",sp.trace(sp.eye(2))==2)
check("mixed_switch_nilpotent",(sp.kronecker_product(sp.Matrix([[0,1],[0,0]]),sp.eye(2)))**2==sp.zeros(4))

# Independent smooth real quadratures: numeric diagnostic, not a proof.
mp.mp.dps=80
A=4*mp.quad(lambda t:1/mp.sqrt(1+mp.sin(t)**2),[0,mp.pi/2])
B=-4*mp.quad(lambda t:mp.sin(t)**2/mp.sqrt(1+mp.sin(t)**2),[0,mp.pi/2])
err=abs(A*B+4*mp.pi)
check("elliptic_numeric_diagnostic",err<mp.mpf("1e-70"))
numeric={"A":mp.nstr(A,40),"B":mp.nstr(B,40),"AB_plus_4pi_abs":mp.nstr(err,10)}

# Actual EC prime-cutoff sources, not only valuation rows invented after the fact.
# Reuse authenticated DT polynomial source definitions; NA's occurrence expansion
# is independently collapsed and checked against the DT aggregate.
root=Path(__file__).resolve().parent.parent
donor=root/"principia_divisionis_terminalis"/"probe.py"
names={"bernoulli","factors","add","scale","logform","vp","vq","flg","H","birth","approx","den"}
ns={"Q":Q,"comb":comb,"prod":prod}
tree=ast.parse(donor.read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),str(donor),"exec"),ns)
na=root/"principia_normalizationis_arithmeticae"
ns["ns"]=ns
ns["B"]=ns["bernoulli"](204)
tree=ast.parse((na/"probe.py").read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in {"occurrence_forms","collapse"}],type_ignores=[]),str(na/"probe.py"),"exec"),ns)
sys.path.insert(0,str(na))
from compiler import Clock, Atom
cut=[17,29,43,59,79,101];S=(3,5,7);bad={2,3,5,7,11}
weights=[16**n*ns["den"](q,S) for n,q in enumerate(cut)]
C=Clock([weights[n]//weights[n-1] for n in range(1,len(cut))])
prev={};hist=[];journals=[];colors=[];last_endpoint={}
for n,q in enumerate(cut):
    p=int(sp.prevprime(q))
    check("fresh_prime_selection",q not in bad and p not in bad and q/2<p<q and sp.isprime(p) and sp.isprime(q))
    g,L,Z=ns["approx"](q,q,ns["B"])
    occ=ns["occurrence_forms"](q,q)
    for rows,forms in zip(occ,(g,L,Z)):
        check("occurrence_collapse",ns["collapse"](rows)==forms)
    xi=ns["add"](g,L)
    check("actual_color_gamma",g[q]==-1 and g.get(p,0)==0)
    check("actual_color_xi",xi[q]==-2*q and xi[p]==2)
    check("actual_color_z",Z[p]==-Q(1,p*p))
    check("actual_color_determinant",g[q]*xi[p]-g.get(p,0)*xi[q]==-2)
    matrix=[[-1,0],[-2*q,2]]
    # The two actual source approximants themselves are entries of relative
    # period matrices after the rational cap change, not merely sums of symbols.
    endpoints=[Q(1,q),Q(factorial(q-1)**2,q**(2*q))]
    combined=[]
    for channel,form,endpoint in (("g",g,endpoints[0]),("xi",xi,endpoints[1])):
        powers={prime:int(v) for prime,v in form.items() if prime}
        check("actual_endpoint_integral_exponents",all(v==powers[prime] for prime,v in form.items() if prime))
        check("actual_endpoint_prime_product",prod(Q(prime)**e for prime,e in powers.items())==endpoint)
        rel=Relative(1,endpoint).compile([Term(f"{n}:{channel}:dlog",0,Q(1))],-form.get(0,Q(0)))
        check("actual_endpoint_cap",list(map(Q,rel["normal"]))==[1,form.get(0,Q(0))])
        cap=-form.get(0,Q(0))
        old,oldcap,oldpowers=last_endpoint.get(channel,(Q(1),Q(0),{}))
        dp={prime:powers.get(prime,0)-oldpowers.get(prime,0) for prime in powers.keys()|oldpowers.keys()}
        edge=Relative(old,endpoint).compile([Term(f"{n}:{channel}:edge",0,Q(1))],cap-oldcap)
        check("actual_edge_prime_ratio",prod(Q(prime)**e for prime,e in dp.items())==endpoint/old)
        check("actual_edge_cap_sewing",Q(edge["normal"][1])-oldcap==Q(rel["normal"][1]))
        combined.append({"channel":channel,"endpoint_prime_powers":sorted(powers.items()),"cap":str(cap),"receipt":rel,
                         "incoming_edge":edge,"signed_edge_powers":sorted(dp.items())})
        last_endpoint[channel]=(endpoint,cap,powers)
    check("combined_endpoint_height",endpoints[1].denominator==q**(2*q))
    for m in (3,9,27,5,25,7,49):
        for tq,tp in product(range(m),repeat=2):
            v=tuple(a%m for a in response(q,tq,tp))
            check("color_inverse",inverse_response(q,*v,m)==(tq,tp))
    for m in (2,4,8,16):
        check("dyadic_color_collision",tuple(a%m for a in response(q,0,0))==tuple(a%m for a in response(q,0,m//2)))
    # A genuine native fast vanishing log-prime sequence still has a unit color.
    for prime in (q,p):
        small=Q(1,prime**prime)
        check("fast_zero_real_bound",prime*small <= Q(1,2**(prime-1)))
        for ell in S:
            check("fast_zero_color_unit",red(small,ell)!=0)
    # Relative paths for all actual source coefficient monomials; keep endpoint unit separate.
    relative=[];unscaled={}
    for channel,form in (("g",g),("xi",xi),("Z",Z)):
        for prime,c in sorted(form.items()):
            P0=Relative(1,prime if prime else q)
            terms=[Term(f"{n}:{channel}:{prime}",0,c)] if prime else []
            cap=0 if prime else -c
            rr=P0.compile(terms,cap)
            check("actual_relative_coordinate",list(map(Q,rr["normal"]))==([c,0] if prime else [0,c]))
            relative.append(rr)
            for ell in S:
                check("actual_source_semilocal",locally_integral(c*weights[n],ell))
            # Tensor with untouched E chart basis; no substitution of arbitrary P entries.
            for e in ("omega","eta"):
                unscaled[f"{channel}/{prime}/{e}"]=c
    u={s:weights[n]*v for s,v in unscaled.items()}
    a0=u.copy()
    for s,v in prev.items():a0[s]=a0.get(s,Q(0))-(weights[n]//weights[n-1])*v
    a0={s:v for s,v in a0.items() if v}
    hist.append(a0);prev=u
    atoms=[Atom(f"{n}:{j}:{s}",n,j,s,v) for j,h in enumerate(hist) for s,v in h.items()]
    rr=C.compile(atoms)
    check("native_mixed_gamma",C.gamma_read(rr)=={s:v for s,v in u.items() if v})
    check("native_mixed_section",C.compile(C.section_atoms(rr))["normal"]==rr["normal"])
    colors.append({"q":q,"p":p,"response_matrix":matrix,"det":-2,
                   "occurrences":sum(map(len,occ)),"relative_paths":len(relative),"compiler_sha256":rr["sha256"],
                   "occurrence_sha256":digest(occ),"relative_sha256":digest(relative),"combined_endpoint_sha256":digest(combined),"xi_endpoint_denominator_bits":endpoints[1].denominator.bit_length()})
    journals.append({"q":q,"p":p,"occurrence":occ,"relative":relative,"combined_endpoints":combined,"weighted_gamma":rr})

parser=argparse.ArgumentParser()
parser.add_argument("--journal",type=Path)
args=parser.parse_args()
if args.journal:args.journal.write_text(json.dumps(journals,indent=2,sort_keys=True)+"\n")
print(json.dumps({"status":"actual geometric mixed sector; exact finite algebra; actual Galois stationarity theorem in manuscript; no general comparison zero-lift",
                  "checks":sum(counts.values()),"exact_checks":sum(counts.values())-counts["elliptic_numeric_diagnostic"],
                  "counts":dict(sorted(counts.items())),"elliptic_numeric_only":numeric,
                  "torsion":torsion,"actual_EC_colors":colors,"clock_weights":weights,
                  "journal_sha256":digest(journals)},indent=2,sort_keys=True))
