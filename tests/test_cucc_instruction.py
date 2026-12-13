from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
import random
import unittest
from observational_succ.cucc_instruction import (
    basis_word, collatz_branches, compile_program, compile_dyadic, green, marked_inverse,
    marked_step, pushforward, radix_abel,
)


def encode(a,b,i,core=1):
    return core*2**a*3**b*5**i


def direct(program,a,b,i):
    ins=program[i]; v=[a,b]
    if ins==('halt',):
        return a,b,i
    j=0 if ins[1]==2 else 1
    if ins[0]=='inc':
        v[j]+=1
        return *v,ins[2]
    if v[j]:
        v[j]-=1
        return *v,ins[3]
    return *v,ins[2]


def full_green_oracle(law):
    # Independently integrate the squared centered primitive of mu-mass*Haar.
    mass=sum(law.values(),Q()); points=sorted(set(law)|{Q(0),Q(1)})
    total=Q(); first=Q(); second=Q()
    for x,y in zip(points,points[1:]):
        total+=law.get(x,0); d=y-x; f=total-mass*x
        first+=f*d-mass*d*d/2
        second+=f*f*d-f*mass*d*d+mass*mass*d**3/3
    return 2*(second-first*first)


class InstructionTests(unittest.TestCase):
    def test_native_compiler(self):
        rng=random.Random(1211)
        for _ in range(48):
            P=tuple(rng.choice((('inc',p,rng.randrange(5)),
                  ('dec',p,rng.randrange(5),rng.randrange(5)),('halt',)))
                  for p in [rng.choice((2,3)) for _ in range(5)])
            B=compile_program(P); bits,D=compile_dyadic(P)
            for a,b,i,c in product(range(5),range(5),range(5),(1,7,11)):
                n=encode(a,b,i,c); j,y=marked_step(n,B)
                self.assertEqual(y,encode(*direct(P,a,b,i),c))
                self.assertEqual(marked_inverse(j,y,B),n)
                z=(2**bits)*c*2**a*3**b+i
                k,u=marked_step(z,D); aa,bb,ii=direct(P,a,b,i)
                self.assertEqual(u,(2**bits)*c*2**aa*3**bb+ii)
                self.assertEqual(marked_inverse(k,u,D),z)
            for a,b in product(range(3),repeat=2):
                n=encode(a,b,0); state=(a,b,0); z=2**bits*n
                for _ in range(40):
                    _,n=marked_step(n,B); state=direct(P,*state)
                    self.assertEqual(n,encode(*state))
                    _,z=marked_step(z,D); aa,bb,ii=state
                    self.assertEqual(z,2**bits*2**aa*3**bb+ii)
    def test_transfer_program_and_collision(self):
        P=(('dec',2,2,1),('inc',3,0),('halt',))
        B=compile_program(P)
        for a,b in product(range(15),repeat=2):
            n=encode(a,b,0)
            for _ in range(2*a+1):
                _,n=marked_step(n,B)
            self.assertEqual(n,encode(0,a+b,2))
        C=collatz_branches()
        # Both 3 and 10 land at 5; a mark is required to undo merging.
        self.assertEqual(pushforward({3:Q(1,2),10:Q(1,2)},C),{5:Q(1)})
        for n in (3,10):
            j,y=marked_step(n,C); self.assertEqual(marked_inverse(j,y,C),n)
    def test_collatz_and_killing(self):
        C=collatz_branches(); K=collatz_branches(True)
        for x in range(1,1001):
            y=x//2 if x%2==0 else (3*x+1)//2
            j,z=marked_step(x,C)
            self.assertEqual(z,y); self.assertEqual(marked_inverse(j,z,C),x)
            expected={} if min(x,y)==1 else {y:Q(1)}
            self.assertEqual(pushforward({x:1},K),expected)
        p={x:Q(1,199) for x in range(2,201)}
        active=list(p)
        for _ in range(80):
            p=pushforward(p,K)
            active=[x//2 if x%2==0 else (3*x+1)//2 for x in active]
            active=[x for x in active if x!=1]
            self.assertEqual(p,{x:Q(c,199) for x,c in Counter(active).items()})
    def test_finite_abel_transport(self):
        for b,M,x,B in product((2,3,16),(5,8,9,17),range(5),(2,5,11)):
            r=Q(B,B+1); mu=radix_abel(b,M,x,r)
            self.assertEqual(sum(mu.values()),1)
            z=x; counts=Counter()
            for n in range(2*B):
                if n>=B: counts[Q(z,M)]+=1
                z=b*z%M
            C=1/(B*(1-r)*r**(2*B-1))
            self.assertTrue(all(Q(c,B)<=C*mu[v] for v,c in counts.items()))
            nu=defaultdict(Q)
            for v,p in mu.items(): nu[b*v%1]+=p
            self.assertLessEqual(sum(abs(mu.get(v,0)-nu.get(v,0)) for v in mu.keys()|nu.keys()),2*(1-r))
            self.assertEqual(green(mu),full_green_oracle(mu))
            self.assertEqual(green(mu,b),full_green_oracle(mu)-full_green_oracle(nu)/b**2)
            self.assertGreaterEqual(green(mu,b),0)
    def test_actual_bbp_green_and_controls(self):
        def force(n):
            return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)
        orbit=[Q(0)]; U=Q(0)
        for n in range(1,65):
            f=force(n); s=8*n-7
            self.assertEqual(f,Q(6,s*(s+3))+Q(4,s*(s+4))+Q(5,s*(s+5)))
            U=16*U+f; orbit.append((16*orbit[-1]+f)%1)
            self.assertEqual(orbit[-1],U%1)
        for N in (8,16,32,64):
            r=Q(N,N+1); mu=defaultdict(Q); nu=defaultdict(Q)
            for j,x in enumerate(orbit[:N]):
                mu[x]+=(1-r)*r**j
                nu[16*x%1]+=(1-r)*r**j
            self.assertEqual(green(mu,16),full_green_oracle(mu)-full_green_oracle(nu)/256)
        # Primitive projection alone is blind to a noninvariant dyadic grid.
        grid={Q(j,16):Q(1,16) for j in range(16)}
        self.assertEqual(green(grid,16),0); self.assertGreater(green(grid),0)
        self.assertGreater(green({Q(0):1},16),0)
    def test_invalid(self):
        with self.assertRaises(ValueError): compile_program((('inc',5,0),))
        with self.assertRaises(ValueError): compile_program((('inc',2,1),))
        with self.assertRaises(ValueError): marked_step(5,compile_program((('halt',),)))
        with self.assertRaises(ValueError): marked_inverse(0,1,compile_program((('inc',2,0),)))
        with self.assertRaises(ValueError): basis_word(0,())

if __name__=='__main__': unittest.main()
