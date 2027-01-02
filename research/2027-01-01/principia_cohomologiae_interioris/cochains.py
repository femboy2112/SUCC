"""Source-locked relative algebraic de Rham cone and finite residual compiler.

C^1 = Laurent differential + oriented endpoint cap.
The normal form is (residue, rational path value minus cap).
No numerical-period zero oracle. Original exponents, cap, and all quotients
are retained. The elliptic and Kummer realizations are documented in README.
"""
from fractions import Fraction as Q
from math import gcd, prod
from dataclasses import dataclass
from functools import reduce
import json, hashlib

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def vp(n,p):
    if n==0: raise ValueError("valuation of zero")
    n=abs(n); k=0
    while n%p==0: n//=p;k+=1
    return k

def locally_integral(x,p):
    return Q(x).denominator%p!=0

def red(x,m):
    x=Q(x)
    return (x.numerator*pow(x.denominator,-1,m))%m

def bezout(a,b):
    if not b:return abs(a),1 if a>=0 else -1,0
    g,s,t=bezout(b,a%b)
    return g,t,s-(a//b)*t

def gcd_section(values):
    g=0;coeff=[]
    for v in values:
        g,s,t=bezout(g,v);coeff=[s*c for c in coeff]+[t]
    return g,coeff

@dataclass(frozen=True)
class Term:
    address: str
    exponent: int  # coefficient of x^(exponent-1) dx; exponent 0 is dlog x
    coeff: Q

class Relative:
    def __init__(self,a,b):
        self.a,self.b=Q(a),Q(b)
        if self.a<=0 or self.b<=0:raise ValueError("positive nonzero rational endpoints")
    def endpoint(self,j):
        return self.b**j-self.a**j
    def compile(self,terms,cap):
        terms=tuple(terms)
        if len({t.address for t in terms})!=len(terms):raise ValueError("duplicate occurrence")
        cap=Q(cap); raw={}; primitive={}
        for t in terms:raw[t.exponent]=raw.get(t.exponent,Q(0))+Q(t.coeff)
        for j,v in raw.items():
            if j:primitive[j]=v/j
        boundary=sum((v*self.endpoint(j) for j,v in primitive.items()),Q(0))
        residue=raw.get(0,Q(0))
        normal=(residue,boundary-cap)
        body={"endpoints":[str(self.a),str(self.b)],"terms":[[t.address,t.exponent,str(t.coeff)] for t in terms],
              "cap":str(cap),"primitive":[[j,str(v)] for j,v in sorted(primitive.items())],
              "primitive_endpoint":str(boundary),"normal":[str(v) for v in normal],
              "carry":"df from primitive, endpoint f(b)-f(a); residual cap=-normal[1]"}
        return {**body,"sha256":digest(body)}
    def check(self,terms,cap,certificate):
        return self.compile(terms,cap)==certificate
    def torsion_order(self,certificate,l):
        if not all(locally_integral(Q(v),l) for _,_,v in certificate["terms"]) or not locally_integral(Q(certificate["cap"]),l):
            raise ValueError("nonintegral input")
        if not (locally_integral(self.a,l) and locally_integral(1/self.a,l)
                and locally_integral(self.b,l) and locally_integral(1/self.b,l)):
            raise ValueError("endpoints are not units")
        if any(Q(v) for v in certificate["normal"]):return None
        return l**max((vp(Q(v).denominator,l) for _,v in certificate["primitive"]),default=0)
    def mod_fiber(self,exponents,values,cap,m):
        """Solve d f=(values,cap) mod m, with unique exponents, no residue slot.
        Return an exact endpoint-constrained fiber and count, not illegal division.
        """
        if len(exponents)!=len(values) or len(set(exponents))!=len(exponents) or 0 in exponents or m<=1:
            raise ValueError("nonzero unique exponents and m>1 required")
        if any(gcd(x.numerator*x.denominator,m)!=1 for x in (self.a,self.b)):
            raise ValueError("endpoints are not units modulo m")
        base=[];steps=[];sizes=[];ends=[]
        for j,v in zip(exponents,values):
            v=red(v,m);g=gcd(j,m)
            if v%g:return None
            step=m//g
            base.append((v//g)*pow(j//g,-1,step)%step if step>1 else 0)
            steps.append(step);sizes.append(g);ends.append(red(self.endpoint(j),m))
        target=(red(cap,m)-sum(a*b for a,b in zip(base,ends)))%m
        # Unit coefficient choices t_i mod g_i; endpoint map to Z/m.
        generators=[a*b for a,b in zip(ends,steps)]
        h,coeff=gcd_section([m]+generators)
        if target%h:return None
        t=[(target//h)*c%g for c,g in zip(coeff[1:],sizes)]
        witness=[(a+s*u)%m for a,s,u in zip(base,steps,t)]
        return {"base":base,"steps":steps,"fiber_sizes":sizes,"endpoint_generators":generators,
                "endpoint_residual":target,"endpoint_content":h,
                "witness":witness,"count":prod(sizes)//(m//h)}
    def reconstruct(self,certificate):
        primitive={j:Q(v) for j,v in certificate["primitive"]}
        r,b=map(Q,certificate["normal"])
        return {**{j:j*v for j,v in primitive.items()},0:r},sum((v*self.endpoint(j) for j,v in primitive.items()),Q(0))-b

def response(q,tq,tp):
    """Residual Kummer color response of g_N, xi_N with actual cutoff N=q."""
    return -tq,-2*q*tq+2*tp

def inverse_response(q,dg,dxi,m):
    if gcd(2,m)!=1:raise ValueError("2 is not a unit")
    return -dg%m, ((dxi-2*q*dg)*pow(2,-1,m))%m
