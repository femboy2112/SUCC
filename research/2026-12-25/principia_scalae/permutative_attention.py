"""Research-only source-marked SUCC/FUCC/CUCC finite attention component.

Mass is declared by the caller, never fabricated from edge legality. We
retain all marks, including zero-mass edges. Fractions give exact real
rational arithmetic; complex phasors carry their numerical precision.
No claim of universal mixing or arithmetic decision is built into this API.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd


@dataclass(frozen=True)
class MarkedEdge:
    mark: object
    forward: object
    reciprocal: object
    mass: F


class MarkedAttention:
    def __init__(self, edges):
        self.edges=tuple(edges)
        if len({e.mark for e in self.edges})!=len(self.edges):
            raise ValueError("distinct realized marks required")
        if any(e.mass<0 for e in self.edges) or sum(F(e.mass) for e in self.edges)!=1:
            raise ValueError("declare normalized nonnegative mass, with missing mass paid separately")
        self.joint={}
        self.mu_x={};self.mu_y={}
        for e in self.edges:
            x,y,m=e.forward,e.reciprocal,F(e.mass)
            self.joint[x,y]=self.joint.get((x,y),F(0))+m
            self.mu_x[x]=self.mu_x.get(x,F(0))+m
            self.mu_y[y]=self.mu_y.get(y,F(0))+m

    def pullback(self,g):
        """K: reciprocal effect to forward effect; zero support excluded."""
        return {x:sum((m*g[y] for (a,y),m in self.joint.items() if a==x and m),F(0))/mu
                for x,mu in self.mu_x.items() if mu}

    def adjoint(self,f):
        """K*: actual marginal-weighted reciprocal action."""
        return {y:sum((m*f[x] for (x,b),m in self.joint.items() if b==y and m),F(0))/mu
                for y,mu in self.mu_y.items() if mu}

    def return_attention(self,g):
        return self.adjoint(self.pullback(g))

    def pair(self,f,g):
        return sum((m*f[x].conjugate()*g[y] for (x,y),m in self.joint.items() if m),F(0))

    @staticmethod
    def inner(mu,f,g):
        return sum((w*f[x].conjugate()*g[x] for x,w in mu.items() if w),F(0))

    def roundtrip_edge_mass(self):
        """Symmetric W on reciprocal report; no product of marginals."""
        ys=[y for y,m in self.mu_y.items() if m]
        return {(y,z):sum((self.joint.get((x,y),F(0))*self.joint.get((x,z),F(0))/m
                              for x,m in self.mu_x.items() if m),F(0))
                for y in ys for z in ys}

    def laplacian_pair(self,f,g):
        return sum((w*(f[y]-f[z]).conjugate()*(g[y]-g[z])
                    for (y,z),w in self.roundtrip_edge_mass().items()),F(0))/2

    def conditional_loss(self,g):
        kg=self.pullback(g)
        return sum((w*abs(g[y]-kg[x])**2 for (x,y),w in self.joint.items() if w),F(0))


def affine_inject(k,b,H,Hnext,c):
    if H<1 or Hnext%H or gcd(b,H)!=1 or not 0<=k<H:
        raise ValueError("invalid marked conductor/domain")
    return (b*(Hnext//H)*k+c)%Hnext


def affine_inverse(y,b,H,Hnext,c):
    if H<1 or Hnext%H or gcd(b,H)!=1 or not 0<=y<Hnext:
        raise ValueError("invalid marked conductor/domain")
    lam=Hnext//H
    if (y-c)%lam:
        return None  # outside marked birth coset
    return 0 if H==1 else ((y-c)//lam*pow(b,-1,H))%H


def affine_character_turn(k,b,H,Hnext,c,h):
    """Exact rational turn identity, including a birth injection."""
    y=affine_inject(k,b,H,Hnext,c)
    actual=F(h*y,Hnext)
    factored=F(h*c,Hnext)+F(h*b*k,H)
    assert (actual-factored).denominator==1
    return actual,factored
