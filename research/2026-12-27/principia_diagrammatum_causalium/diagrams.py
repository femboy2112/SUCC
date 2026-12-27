"""Exact, source-tagged arithmetic diagrams. No quantum or probabilistic ansatz."""
from fractions import Fraction as F
from math import comb, prod
from dataclasses import dataclass
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import sys
from xml.sax.saxutils import escape

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("diagram_occupation",HERE.parent/"principia_occupationis_singularis/occupation.py")
OS=module_from_spec(spec);sys.modules[spec.name]=OS;spec.loader.exec_module(OS)
DC,R,N,GC=OS.DC,OS.R,OS.N,OS.R.GC
RHO=F(2,3)


def ranks(word):
    w=tuple(word)
    if any(type(k) is not int or k<1 for k in w):
        raise ValueError("positive odd-step ranks")
    return w


@dataclass(frozen=True)
class Affine:
    """u -> a*u+b. Composition is chronological, not commutative."""
    a:F
    b:F
    def __call__(self,u):
        return self.a*u+self.b
    def then(self,other):
        return Affine(other.a*self.a,other.a*self.b+other.b)
    def reserve(self):
        return ReserveArrow(1/self.a,self.b/self.a)
    def jet(self,m):
        if type(m) is not int or m<0:raise ValueError("nonnegative jet degree")
        return tuple(tuple(comb(i,l)*self.a**l*self.b**(i-l) if l<=i else F(0)
                           for l in range(m+1)) for i in range(m+1))


@dataclass(frozen=True)
class ReserveArrow:
    """Multiplicative clock and additive interaction-picture cocycle."""
    g:F
    d:F
    def then(self,other):
        return ReserveArrow(self.g*other.g,self.d+self.g*other.d)


def vertex(k):
    if type(k) is not int or k<1:raise ValueError("positive rank")
    return Affine(F(3,2**k),1-F(2,2**k))


def compile_word(word):
    """Ungated formal diagrams + exact Newton / ternary endpoint gates."""
    w=ranks(word); P=Q=1; C=B=0; f=Affine(F(1),F(0)); rows=[]
    for k in w:
        e=P*(2**k-2)
        C=3*C+P; B=3*B+e
        P*=2**k; Q*=3; f=f.then(vertex(k))
        assert B==C+P-Q and f==Affine(F(Q,P),F(B,P))
        V=P.bit_length()-1
        inv,_=N.newton_inverse(Q,2,V+1)
        residue=((P-C)*inv)%(2*P)
        assert residue%2==1
        ternary=(C*pow(P,-1,Q))%Q
        rows.append(dict(P=P,Q=Q,C=C,B=B,E=e,V=V,source_residue=residue,
                         output_ternary=ternary))
    return dict(word=w,P=P,Q=Q,C=C,B=B,affine=f,rows=rows,
                residue=rows[-1]["source_residue"] if rows else 1,
                modulus=2*P,output_ternary=rows[-1]["output_ternary"] if rows else 0)


def read_word(x,word):
    """No gate-free extrapolation on the positive integer source."""
    if type(x) is not int or x<1 or x%2!=1:raise ValueError("positive odd source")
    f=compile_word(word)
    if x%f["modulus"]!=f["residue"]:raise ValueError("source does not fund diagram")
    states=[x]
    for k,row in zip(f["word"],f["rows"]):
        old=states[-1]; assert R.valuation(3*old+1,2)==k
        y=(3*old+1)//2**k; states.append(y)
        assert row["P"]*y==row["Q"]*x+row["C"]
        assert row["P"]*(y+1)==row["Q"]*(x+1)+row["B"]
        assert y%row["Q"]==row["output_ternary"]
    return states


def actual_ranks(x,n):
    if type(n) is not int or n<0 or type(x) is not int or x<1 or x%2!=1:
        raise ValueError("positive odd source / nonnegative horizon")
    w=[]
    for _ in range(n):
        k=R.valuation(3*x+1,2);w.append(k);x=(3*x+1)//2**k
    return tuple(w)


def history(x,word,verify=False):
    """Actual performed history; integer vertex, shifted and ordinary Gamma tapes."""
    w=ranks(word); f=compile_word(w); states=read_word(x,w)
    gamma=[F(1)]; d=[]; A=[F(1)]; W=[F(x+1)]; edges=[]
    for j,(k,rr) in enumerate(zip(w,f["rows"])):
        u,y=states[j:j+2]; g=F(rr["P"],rr["Q"])
        charge=g*(1-F(2,2**k))
        assert charge==F(rr["E"],rr["Q"])==g-RHO*gamma[-1]>=0
        assert (charge==0)==(k==1)
        A.append(F(1)+F(rr["C"],rr["Q"]*x))
        assert A[-1]-A[-2]==gamma[-1]/(3*x)
        W.append(g*(y+1))
        assert W[-1]-W[-2]==charge
        assert W[-1]==x*A[-1]+g
        ar,br=R.rail(u),R.rail(y)
        if k==1:assert (br["a"],br["c"])==(ar["a"]-1,ar["c"]+1)
        else:
            assert ar["a"]==1 and F(1,2)*g<=charge<g
            assert (br["c"]>0)==(k%2==1)
        edges.append(dict(j=j,x=u,y=y,k=k,source_a=ar["a"],source_c=ar["c"],
                          target_a=br["a"],target_c=br["c"],d=charge,
                          gamma_before=gamma[-1],gamma_after=g,**rr))
        gamma.append(g);d.append(charge)
    assert sum(d)==sum(gamma[:-1])/3+gamma[-1]-1==W[-1]-W[0]
    assert f["affine"].reserve()==ReserveArrow(gamma[-1],sum(d))
    assert GC.apply(1,RHO,[F(1),*d])==gamma
    assert GC.apply(-1,RHO,gamma)==[F(1),*d]
    assert GC.apply(1,F(1),[F(x+1),*d])==W
    if w:
        raw=[e["E"] for e in edges]; ordinary=[e["P"]//2**e["k"] for e in edges]
        assert GC.apply(1,F(3),raw)==[e["B"] for e in edges]
        assert GC.apply(-1,F(3),[e["B"] for e in edges])==list(map(F,raw))
        assert GC.apply(1,F(3),ordinary)==[e["C"] for e in edges]
        assert GC.apply(-1,F(3),[e["C"] for e in edges])==list(map(F,ordinary))
    if verify:
        # Native ordered PP/Gamma and exact Talisman port on all integer lanes;
        # the rational vertex is their exact ratio, not an inferred sign.
        p=R.PP.word(w)
        assert (p.P,p.H,p.C)==(f["P"],f["Q"],f["C"])
        if w:
            z=R.R.gamma_completion((x-1)//2,w)
            assert z["states"]==tuple(states)
        for e in edges:
            for key in ("x","y","P","Q","C","B","E","V","k","source_residue","output_ternary"):
                assert R.exact_port(e[key])["decoded"]==e[key]
    return dict(x=x,word=w,states=states,edges=edges,gamma=gamma,d=d,A=A,W=W,
                total=sum(d),compiled=f)


def native_history(h,blocks,verify=False):
    """Join macro Newton/Gamma/Talisman receipts to actual (not virtual) clock."""
    z=OS.source_reserve(h,blocks,verify)
    raw=z["history"]
    w=tuple(k for row in raw["rows"] for k in (1,)*(row["ell"]-1)+(row["r"]+1,))
    s=history(h,w,verify)
    assert len(w)==raw["J"] and sum(w)==raw["J"]+raw["R"]
    assert s["states"][-1]==raw["end"] and s["A"][-1]==raw["ordinary_product"]
    for row in raw["rows"]:
        assert s["states"][row["J"]]==row["end"]
        assert s["edges"][row["J"]-1]["k"]==row["r"]+1
    return dict(**s,macro=z)


def jet_polynomial(word,m):
    """Coefficient of initial u^l in terminal u^m, via independent local jets."""
    if type(m) is not int or m<0:raise ValueError("nonnegative degree")
    w=ranks(word); T=Affine(F(1),F(0)).jet(m)
    for k in w:
        M=vertex(k).jet(m)
        T=tuple(tuple(sum(M[i][j]*T[j][l] for j in range(m+1))
                      for l in range(m+1)) for i in range(m+1))
    assert T==compile_word(w)["affine"].jet(m)
    return T


def interaction_diagrams(s,m):
    """Coefficient of formal t^m in exp(t*W): occupation counts per vertex.
    Dynamic convolution does not enumerate exponentially many multiedges.
    """
    if type(m) is not int or m<0:raise ValueError("nonnegative degree")
    # Multinomial integer factorial-normalized coefficient m! [t^m].
    row=tuple(F(s["x"]+1)**k for k in range(m+1))
    for d in s["d"]:
        row=tuple(sum(comb(k,l)*row[l]*d**(k-l) for l in range(k+1))
                  for k in range(m+1))
    assert row==tuple(s["W"][-1]**k for k in range(m+1))
    return row


def loop(word,source=None):
    """Every nonempty formal word closes on one odd rational in Z_(2,3).
    Loop closure is not integer membership; positive rational ghosts explicit.
    """
    w=ranks(word)
    if not w:raise ValueError("nonempty loop")
    f=compile_word(w);P,Q,C=f["P"],f["Q"],f["C"]
    q=F(C,P-Q); y=q; orbit=[q]
    for k in w:
        y=(3*y+1)/2**k;orbit.append(y)
        assert y.numerator%2 and y.denominator%2 and y.denominator%3
    assert y==q
    for x,y,k in zip(orbit,orbit[1:],w):
        z=3*x+1
        assert z!=0 and R.valuation(abs(z.numerator),2)==k
    integer=q.denominator==1 and q>0
    if integer:assert read_word(int(q),w)[-1]==q
    d=dict(fixed=q,orbit=orbit,positive=q>0,integer_cycle=integer,
           numerator=C,denominator=P-Q,resonance_ratio=F(P,Q))
    if source is not None:
        if type(source) is not int or source<1 or source%2!=1:raise ValueError("positive odd source")
        if source==q:d["repeat_ceiling"]=None
        else:
            val=R.valuation(abs((F(source)-q).numerator),2)
            d["repeat_ceiling"]=(val-1)//f["rows"][-1]["V"]
    return d


def deep_vertex_census(s,b,c):
    """Exact incoming -1/3 and outgoing joint -1 cells; no ternary -1/3."""
    if type(b) is not int or b<1 or type(c) is not int or c<0:
        raise ValueError("native depth")
    D=2**b*3**c; a=z=j=F(0); n=0
    for e in s["edges"]:
        incoming=e["k"]>=b
        outgoing=(e["y"]+1)%D==0
        if incoming:a+=e["d"]
        if outgoing:z+=e["d"]
        if incoming and outgoing:j+=e["d"];n+=bool(e["d"])
    assert j<=min(a,z)<=s["total"]
    return dict(modulus=D,incoming=a,outgoing=z,joint=j,count=n,total=s["total"])


def tail_vertex_bound(s,m):
    """Exact retrospective gate, plus RC conditional bound for separated receivers."""
    if type(m) is not int or m<1:raise ValueError("positive receiver height cutoff")
    K=max((e["k"] for e in s["edges"] if e["y"]<m and e["d"]),default=1)
    selected=sum(e["d"] for e in s["edges"] if e["k"]>K)
    assert selected<=sum(e["d"] for e in s["edges"] if e["y"]>=m)
    L=m.bit_length()-1
    reciprocal=F(384 if L>=255 else 16384,2**(L//40))
    # This is conditional; no finite-prefix distinctness -> separation inference.
    return dict(height=m,record_rank=K,high_rank_charge=selected,
                separated_bound=s["x"]*s["A"][-1]*reciprocal)


def svg_example(s):
    """Actual diagram with exact finite vertex labels; no manual graph data."""
    width=870; height=276
    n=len(s["word"]); dx=720/max(n,1); xs=[75+i*dx for i in range(n+1)]
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="Actual Collatz path and its exact virtual-pole discharge vertices">',
         '<rect width="870" height="276" rx="12" fill="#f8fafc"/>',
         '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8Z" fill="#0f766e"/></marker></defs>',
         '<g font-family="DejaVu Sans, sans-serif" font-size="13" fill="#0f172a">',
         '<text x="24" y="24" font-size="16" font-weight="bold">Actual odd-state line / exact interaction-picture vertices</text>',
         '<text x="24" y="50" fill="#475569">Green: carried integer line; orange: nonzero discharge source. Time increases rightward.</text>',
         '<path d="M55 229 H815" stroke="#b45309" stroke-dasharray="6 5" opacity=".7"/>',
         '<text x="25" y="254" fill="#92400e">−1/3 is the valuation center, not an independently realized particle source.</text>']
    for x,y in zip(xs,s["states"]):
        out.append(f'<circle cx="{x:g}" cy="108" r="5" fill="#0f766e"/><text x="{x:g}" y="89" text-anchor="middle">{escape(str(y))}</text>')
    for j,e in enumerate(s["edges"]):
        x,y=xs[j:j+2];mid=(x+y)/2
        out.append(f'<path d="M{x+6:g} 108 H{y-7:g}" stroke="#0f766e" stroke-width="2" marker-end="url(#a)"/><text x="{mid:g}" y="75" text-anchor="middle">k={e["k"]}</text>')
        out.append(f'<text x="{mid:g}" y="130" text-anchor="middle">a={escape(str(vertex(e["k"]).a))}</text>')
        if e["d"]:
            out.append(f'<path d="M{y:g} 225 q-10 -7 0 -14 t0 -14 t0 -14 t0 -14 t0 -14 t0 -14 t0 -14 L{y:g} 114" fill="none" stroke="#b45309" stroke-width="2"/>')
            out.append(f'<text x="{y-5:g}" y="181" text-anchor="end" fill="#92400e">d={escape(str(e["d"]))}</text>')
        else:out.append(f'<text x="{mid:g}" y="158" text-anchor="middle" fill="#0f766e">free (−1 rail)</text>')
    out.append('</g></svg>')
    return "\n".join(out)+"\n"


def periodic_tail(s,start,period):
    """Exact rational temporal Gamma series from a witnessed repeated state.
    G(z) = prefix(z) + z**start * block(z)/(1-ratio*z**period).
    """
    if type(start) is not int or start<0 or type(period) is not int or period<1:
        raise ValueError("valid onset and period")
    if start+period>=len(s["states"]) or s["states"][start]!=s["states"][start+period]:
        raise ValueError("no witnessed closure")
    ratio=s["gamma"][start+period]/s["gamma"][start]
    assert ratio>1
    root=s["states"][start]==1
    if root:assert ratio==F(4,3)**period
    else:
        assert min(s["states"][start:start+period])>=3
        assert ratio<=F(10,9)**period
    return dict(start=start,period=period,ratio=ratio,root=root,
                prefix=tuple(s["gamma"][:start]),block=tuple(s["gamma"][start:start+period]),
                radius_power=1/ratio)


def series_coefficient(series,j):
    if type(j) is not int or j<0:raise ValueError("nonnegative coefficient index")
    if j<series["start"]:return series["prefix"][j]
    q,r=divmod(j-series["start"],series["period"])
    return series["block"][r]*series["ratio"]**q


def svg_loops():
    """Loop controls with common convention: edge label is an actual odd rank."""
    t=loop((1,3)); root=loop((2,))
    assert t["positive"] and not t["integer_cycle"] and root["integer_cycle"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 870 300" role="img" aria-label="Two closed rational diagrams, only one integer-admissible">
<rect width="870" height="300" rx="12" fill="#f8fafc"/>
<defs><marker id="g" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8Z" fill="#0f766e"/></marker><marker id="o" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8Z" fill="#b45309"/></marker></defs>
<g font-family="DejaVu Sans, sans-serif" font-size="14" fill="#0f172a">
<text x="24" y="29" font-size="17" font-weight="bold">Closed diagrams: 2-adic consistency is not integer membership</text>
<path d="M435 48 V272" stroke="#cbd5e1"/>
<text x="218" y="63" text-anchor="middle" font-weight="bold" fill="#92400e">Rational ghost (1, 3)</text>
<path d="M114 147 C114 75 322 75 322 147" fill="none" stroke="#b45309" stroke-width="2.5" marker-end="url(#o)"/>
<path d="M322 153 C322 225 114 225 114 153" fill="none" stroke="#b45309" stroke-width="2.5" marker-end="url(#o)"/>
<circle cx="114" cy="150" r="6" fill="#b45309"/><circle cx="322" cy="150" r="6" fill="#b45309"/>
<text x="100" y="154" text-anchor="end">{t["orbit"][0]}</text><text x="336" y="154">{t["orbit"][1]}</text>
<text x="218" y="116" text-anchor="middle">k=1</text><text x="218" y="191" text-anchor="middle">k=3</text>
<text x="218" y="254" text-anchor="middle">(16 − 9)x = 5; 7 does not divide 5</text>
<text x="652" y="63" text-anchor="middle" font-weight="bold" fill="#0f766e">Integer root (2)</text>
<path d="M652 198 C516 198 516 93 652 93 C788 93 788 198 659 198" fill="none" stroke="#0f766e" stroke-width="2.5" marker-end="url(#g)"/>
<circle cx="652" cy="198" r="6" fill="#0f766e"/>
<text x="652" y="145" text-anchor="middle">k=2</text><text x="652" y="223" text-anchor="middle">{root["fixed"]}</text>
<text x="652" y="254" text-anchor="middle">(4 − 3)x = 1; integer gate passes</text>
</g></svg>
'''
