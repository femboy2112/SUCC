"""Exact source-locked CUCC coefficient compiler. No numeric-zero oracle.
Only the declared weighted chronological algebra and fixed formal spectators.
Raw occurrence records and the canonical representative are both retained.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import reduce
from math import gcd, prod
import hashlib
import json

def digest(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

def bezout(a, b):
    if b == 0:
        return a, 1, 0
    g, s, t = bezout(b, a % b)
    return g, t, s - (a // b) * t

def content_section(values):
    g, coeff = 0, []
    for v in values:
        g, s, t = bezout(g, v)
        coeff = [s * c for c in coeff] + [t]
    # Compress a Bezout certificate in the normalized first window modulus.
    # This keeps each coefficient <= len(values)*max(normalized windows),
    # rather than multiplying worst-case costs of Euclidean compositions.
    normalized=[v//g for v in values]
    pivot=normalized[0]
    tail=[c % pivot for c in coeff[1:]]
    numerator=1-sum(c*v for c,v in zip(tail,normalized[1:]))
    assert numerator % pivot == 0
    return g, (numerator//pivot,*tail)

@dataclass(frozen=True)
class Atom:
    address: str
    row: int
    col: int
    spectator: str
    amount: Q

class Clock:
    def __init__(self, weights):
        self.weights = tuple(weights)
        if any(type(v) is not int or v <= 0 for v in self.weights):
            raise ValueError("positive integral clock weights required")
        self.n = len(weights) + 1
        self.windows = tuple(tuple(prod(self.weights[j:j+k]) for j in range(self.n-k))
                             for k in range(self.n))
        self.contents, self.bezout = map(tuple, zip(*(content_section(w) for w in self.windows)))
        self.source = digest({"weights": self.weights, "origin": 0})
    def entry(self, row, col):
        if not (0 <= row < self.n and 0 <= col < self.n):
            raise ValueError("out of carrier")
        k = row-col
        return (k, self.windows[k][col], self.windows[k][col]//self.contents[k]) if k >= 0 else (k, 0, 0)
    def compile(self, atoms):
        atoms = tuple(atoms)
        if len({a.address for a in atoms}) != len(atoms):
            raise ValueError("duplicate occurrence address")
        nf, records = {}, []
        for a in atoms:
            k, old, new = self.entry(a.row, a.col)
            if k >= 0:
                nf[(a.spectator,k)] = nf.get((a.spectator,k),Q(0)) + a.amount*new
            records.append([a.address,a.row,a.col,a.spectator,str(a.amount),k,old,new])
        normal = [[s,k,str(v)] for (s,k),v in sorted(nf.items()) if v]
        # Primitive section of the actual column-pairing map, using integral Bezout coefficients.
        section = [[s,k+j,j,str(Q(v)*b)] for s,k,v in normal
                   for j,b in enumerate(self.bezout[k]) if b]
        # Carry is the signed RAW record minus this section. Keeping both gives exact recovery.
        original = [[s,k,str(Q(v)*self.contents[k])] for s,k,v in normal]
        body = {"source":self.source,"contents":list(self.contents),"raw":records,
                "normal":normal,"original":original,"section":section,
                "carry":"raw-minus-section (signed occurrences, no erasure)"}
        return {**body,"sha256":digest(body)}
    def check(self, atoms, receipt):
        return self.compile(atoms) == receipt
    def section_atoms(self, receipt):
        return [Atom(f"section:{i}",r,c,s,Q(v)) for i,(s,r,c,v) in enumerate(receipt["section"])]
    def gamma_read(self, receipt):
        result = {}
        for s,k,v in receipt["original"]:
            result[s] = result.get(s,Q(0))+Q(v)
        return {s:v for s,v in result.items() if v}
    def rank(self, modulus):
        # Image of disjoint powers J^k over a prime field.
        return sum(d % modulus != 0 for d in self.contents)
    def local_lift(self, k, original, modulus):
        # ALL possibilities mod modulus are described by x=x0+j*m/g.
        # No division by a nonunit; return ambiguity count as retained carry.
        d=self.contents[k]; g=gcd(d,modulus)
        if original % g:
            return None
        m=modulus//g
        x=(original//g)*pow(d//g,-1,m)%m if m>1 else 0
        return x,m,g

def fixed_polynomial(terms):
    """Each (monomial tuple, rational coefficient, source address) stays addressable."""
    z={}
    for mon,v,_ in terms:
        mon=tuple(sorted(mon))
        z[mon]=z.get(mon,Q(0))+v
    return {k:v for k,v in z.items() if v}

def poly_mul(a,b):
    z={}
    for x,u in a.items():
        for y,v in b.items():
            k=tuple(sorted(x+y));z[k]=z.get(k,Q(0))+u*v
    return {k:v for k,v in z.items() if v}

def poly_add(a,b,c=1):
    z=a.copy()
    for k,v in b.items():z[k]=z.get(k,Q(0))+c*v
    return {k:v for k,v in z.items() if v}
