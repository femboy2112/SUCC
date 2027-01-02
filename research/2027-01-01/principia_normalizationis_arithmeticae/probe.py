"""Exact tests; standard library, plus independent Sympy checks when available."""
from compiler import *
from collections import Counter
from copy import deepcopy
from math import comb
from random import Random
import sympy as sp

counts=Counter()
def check(name,b):
    assert b,name
    counts[name]+=1

rng=Random(20270101)
fixtures=[[1]*4,[16]*4,[16,48,16,16],[5,7,11,13]]
clocks=fixtures+[[rng.choice([2,3,4,5,7,11,16,48]) for _ in range(rng.randrange(2,9))] for _ in range(60)]
rank_table=[]
for weights in clocks:
    C=Clock(weights)
    n=C.n
    J=sp.zeros(n)
    for j,w in enumerate(weights): J[j+1,j]=w
    for k in range(n):
        check("bezout",sum(a*b for a,b in zip(C.windows[k],C.bezout[k]))==C.contents[k])
        check("bezout_tame",max(map(abs,C.bezout[k]))<=len(C.windows[k])*max(C.windows[k])//C.contents[k])
        B=J**k/C.contents[k]
        check("integral_saturation",all(x.is_Integer for x in B))
        check("primitive_content",reduce(gcd,(abs(int(x)) for x in B))==1)
        for l in range(n-k):
            q,rem=divmod(C.contents[k+l],C.contents[k]*C.contents[l])
            check("saturated_algebra_products",rem==0 and B*(J**l/C.contents[l])==q*(J**(k+l)/C.contents[k+l]))
    for modulus in (2,3,4,5,8,9,16,25):
        for k,d in enumerate(C.contents):
            for t in range(modulus):
                sol=[v for v in range(modulus) if d*v%modulus==t]
                a=C.local_lift(k,t,modulus)
                check("residual_all_fibers",(a is None and not sol) or (a is not None and sol==[a[0]+j*a[1] for j in range(a[2])]))
    atoms=[Atom(str(j),rng.randrange(n),rng.randrange(n),rng.choice(["C0","C1","C2"]),Q(rng.randrange(-23,24))) for j in range(50)]
    r=C.compile(atoms)
    sec=C.section_atoms(r)
    row=C.compile(sec)
    check("section",row["normal"]==r["normal"] and row["original"]==r["original"])
    carried=atoms+[Atom("negative-"+a.address,a.row,a.col,a.spectator,-a.amount) for a in sec]
    check("carry_kernel",C.compile(carried)["normal"]==[])
    check("receipt",C.check(atoms,r))
    for field in ("raw","normal","original","section","source","contents","sha256"):
        mutant=deepcopy(r);mutant[field]=None
        check("receipt_mutation",not C.check(atoms,mutant))
    for s in ["C0","C1","C2"]:
        for k in range(n):
            independent=sum(a.amount*int((J**k)[a.row,a.col]) for a in atoms if a.spectator==s)
            observed={(s,k):Q(v) for s,k,v in r["original"]}.get((s,k),0)
            check("independent_matrix_read",independent==observed)
    for p in (2,3,5,7):
        check("residual_rank",C.rank(p)==sum(any(int(x)%p for x in J**k) for k in range(n)))
    if weights in fixtures:
        rank_table.append({"weights":weights,"contents":C.contents,"ranks":[C.rank(p) for p in (2,3,5,7)]})

# Known actual BBP null: rational exact one-form and positive Cayley quarter circuit.
x=sp.symbols("x")
P=4-2*x**3-x**4-x**5
A=(2-x*x)/(x*x-2*x+2)
f=P/(16-x**8)
check("BBP_one_form",sp.cancel(f-sp.diff(A,x)/A/8-1/(4*(1+(x-1)**2)))==0)
check("BBP_endpoint_log",A.subs(x,0)==A.subs(x,1)==1)
z=(1+sp.I*(x-1))/(1-sp.I*(x-1))
check("BBP_cayley_form",sp.cancel(sp.diff(z,x)/z-2*sp.I/(1+(x-1)**2))==0)
check("BBP_cayley_endpoints",sp.simplify(z.subs(x,0))==-sp.I and z.subs(x,1)==1)
check("BBP_mutation",sp.cancel((P+1)/(16-x**8)-sp.diff(A,x)/A/8-1/(4*(1+(x-1)**2)))!=0)
# tau - 32*i*I = 0; normal form in Gaussian integer coordinates of I.
def tate_normal(a,b): return sp.expand(a+32*sp.I*b)
check("BBP_closed_relation",tate_normal(-32*sp.I,1)==0)
check("BBP_closed_mutant",tate_normal(-31*sp.I,1)!=0)

# Real EC chronology. Reuse the authenticated DT Bernoulli forms by importing
# only definition nodes (not its top-level test runner). This dependency is explicit.
import ast
import argparse
from pathlib import Path
donor=Path(__file__).resolve().parent.parent/"principia_divisionis_terminalis"/"probe.py"
tree=ast.parse(donor.read_text())
names={"bernoulli","factors","add","scale","logform","vp","vq","flg","H","birth","approx","den","pcut"}
ns={"Q":Q,"comb":comb,"prod":prod}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),str(donor),"exec"),ns)
cut=[ns["pcut"](n) for n in range(6)]
B=ns["bernoulli"](2*max(cut)+2)
S=(3,5,7)
w=[16**n*ns["den"](N,S)**2 for n,N in enumerate(cut)]
C=Clock([w[j]//w[j-1] for j in range(1,len(w))])
history=[]; prev={}; expected=[]; raw_forms=[]; journals=[]
def occurrence_forms(N,m):
    records=[[],[],[]]
    def emit(i,address,k,v):
        records[i].append([address,k,str(Q(v))])
    def log(i,address,n,c):
        fs=ns["factors"](n)
        if not fs: emit(i,address+"/unit",0,0)
        for p,e in fs.items():
            for j in range(e):emit(i,f"{address}/{p}/{j}",p,c)
    for j in range(1,N+1):emit(0,f"H/{j}",0,Q(1,j))
    emit(0,"endpoint",0,-Q(1,2*N));log(0,"logN",N,-1)
    emit(1,"linear",0,2*N);log(1,"logN",N,-(2*N+1))
    for j in range(1,N+1):log(1,f"factorial/{j}",j,2)
    emit(2,"endpoint",0,-Q(1,N));log(2,"logN",N,-Q(1,N)-Q(1,2*N*N))
    for j in range(1,N):log(2,f"dirichlet/{j}",j,-Q(1,j*j))
    for k in range(1,m+1):
        z=B[2*k]/(2*k*N**(2*k))
        emit(0,f"birth/{k}",0,z)
        emit(1,f"birth/{k}",0,-2*N*z/Q(2*k-1))
        for j in range(2,2*k+1):emit(2,f"birth/{k}/H/{j}",0,2*k*z/(N*j))
        log(2,f"birth/{k}/logN",N,-2*k*z/N)
    return records

def collapse(records):
    out={}
    for address,k,v in records:out[k]=out.get(k,Q(0))+Q(v)
    return {k:v for k,v in out.items() if v}

for n,N in enumerate(cut):
    g,L,Z=ns["approx"](N,N,B)
    occurrence=occurrence_forms(N,N)
    for i,form in enumerate((g,L,Z)):
        check("EC_occurrence_replay",collapse(occurrence[i])==form)
        check("EC_occurrence_unique",len({a for a,_,_ in occurrence[i]})==len(occurrence[i]))
    def poly(form): return {(str(k),) if k else ():v for k,v in form.items()}
    xi=poly_add(poly(g),poly(L))
    jplus=poly_mul(poly(Z),{("inv_zeta2",):Q(1)})
    jminus=poly_add(poly_add(xi,{():Q(1)},-1),jplus,-1)
    elliptic=poly_add(xi,{("2",):Q(5,2)},-1)
    check("EC_reflected_alias",poly_add(poly_add(poly_add(jminus,jplus),{():Q(1)}),xi,-1)=={})
    check("EC_elliptic_alias",poly_add(poly_add(elliptic,{("2",):Q(5,2)}),xi,-1)=={})
    # Fixed coefficient labels; not numerical variables to be moved by switches.
    # A nontrivial quadratic relation-candidate, plus actual same-source birth.
    p=poly_add(poly_mul(poly_mul(poly(g),poly(L)),{("C0",):Q(1)}),
               poly_mul(poly(Z),{("C1",):Q(1)}))
    p=poly_add(p,poly_mul(poly(ns["birth"](N,N+1,B)[0]),{("C2",):Q(1)}))
    u={k:v*w[n] for k,v in p.items()}
    a=poly_add(u,prev,-(w[n]//w[n-1]) if n else -1)
    for mon,v in a.items():
        check("EC_local_integral",all(v.denominator%p0 for p0 in S))
    expected.append({"/".join(k):v for k,v in u.items() if v})
    history.append(a); prev=u
    raw_forms.append({"N":N,"m":N,"forms":[{str(k):str(v) for k,v in h.items()} for h in (g,L,Z)],
                      "birth":str(ns["birth"](N,N+1,B)[0][0]),"weights":w[n]})
    # Original address (j, row n, formal prime monomial), no mixing between spectators.
    atoms=[Atom(f"{n}:{j}:{'/'.join(mon)}",n,j,"/".join(mon),v)
           for j,h in enumerate(history) for mon,v in h.items()]
    r=C.compile(atoms)
    check("EC_actual_gamma",C.gamma_read(r)==expected[n])
    check("EC_actual_section",C.compile(C.section_atoms(r))["normal"]==r["normal"])
    check("EC_original_source_receipt",C.check(atoms,r))
    raw_forms[-1]["receipt_sha256"]=r["sha256"]
    raw_forms[-1]["raw_count"]=len(r["raw"])
    raw_forms[-1]["occurrence_count"]=sum(map(len,occurrence))
    raw_forms[-1]["occurrence_sha256"]=digest(occurrence)
    journals.append({"N":N,"clock":n,"origin":0,"occurrences":occurrence,
                     "polynomial_DAG":"C0*g*L+C1*Z+C2*next_gamma_birth; u=w*F; a=u-lambda*prev",
                     "next_gamma_birth":raw_forms[-1]["birth"],"compiler_receipt":r})

# Top-degree polarization on a FULL two-channel factorial grid. Exact finite
# discriminator only; no assignment of these colors to actual gamma/xi periods.
from math import factorial
for d in range(1,7):
    for trial in range(20):
        coef={(i,j):rng.randrange(-7,8) for i in range(d+1) for j in range(d+1-i)}
        def F(a,b):return sum(v*a**i*b**j for (i,j),v in coef.items())
        for k in range(d+1):
            l=d-k
            response=sum((-1)**(d-i-j)*comb(k,i)*comb(l,j)*F(3+i,5+j)
                         for i in range(k+1) for j in range(l+1))
            check("top_degree_factorial",response==factorial(k)*factorial(l)*coef[k,l])
parser=argparse.ArgumentParser()
parser.add_argument("--journal",type=Path)
args=parser.parse_args()
if args.journal:
    args.journal.write_text(json.dumps(journals,sort_keys=True,indent=2)+"\n")


print(json.dumps({"status":"exact finite compiler, actual EC prefix and BBP Tate certificate; XXIX comparison open",
                  "checks":sum(counts.values()),"counts":dict(sorted(counts.items())),
                  "rank_table":rank_table,"ec":{"cutoffs":cut,"weights":w,"contents":C.contents,
                  "source_forms_sha256":digest(raw_forms),"prefix_receipts":[{k:r[k] for k in ("N","raw_count","receipt_sha256","occurrence_count","occurrence_sha256")} for r in raw_forms]},
                  "BBP":{"relation":"tau - 32i I = 0","winding":"positive quarter path, four rotated copies","analytic_proof":"README, not symbolic-integration oracle"}},
                 sort_keys=True,indent=2))
