import importlib.util
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import unittest
from observational_succ.duck_bbp import forcing as original

def load(name,sub,file):
    p=Path(__file__).resolve().parents[1]/'research'/'2026-12-26'/sub/file
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
s=load('solenoid','principia_solenoidis_adelici','solenoid.py')
r=load('resonance','principia_geminorum_resonantiae','resonance.py')

class SolenoidTests(unittest.TestCase):
    def test_births(self):
        for q in range(1,1000,2):
            n=s.birth(q)
            self.assertTrue(any((8*n-i)%q==0 for i,w in s.LANES))
            self.assertFalse(any((8*t-i)%q==0 for t in range(1,n) for i,w in s.LANES))
    def test_source(self):
        for n in range(1,600):
            self.assertEqual(original(n),s.forcing(n))
    def test_history(self):
        U=F(0); M=H=1
        for n in range(1,513):
            U=16*U+original(n);M=s.odd_envelope(M,n);H=lcm(H,U.denominator)
            self.assertEqual(H,M)
    def test_fingerprint(self):
        U=F(0);M=1
        for n in range(1,129):
            U=16*U+original(n);M=s.odd_envelope(M,n)
            for p in s.primes_to(8*n):
                if p<3 or M%p: continue
                q=p**s.valuation(M,p)
                if q<5: continue
                n0,z=s.fingerprint(q,n)
                self.assertEqual(z,s.sheet_prefix(q,n))
                self.assertTrue(z)
                self.assertEqual(s.modfrac(q*U,p)*pow(16,n0-n,p)%p,s.modfrac(z,p))
                self.assertEqual(U.denominator%q==0,s.modfrac(z,p)!=0)
    def test_crt_and_characters(self):
        moduli=(25,7,11,13,17,19,23)
        for a in range(-30,31):
            residues=tuple(a*(j+1) for j in range(len(moduli)))
            D,k,lift=s.pack(residues,moduli)
            self.assertEqual(s.unpack(k,moduli),tuple(v%q for v,q in zip(residues,moduli)))
            self.assertEqual(lift%1,F(k,D))
            for h in (F(-7,18),F(1,4),F(11,27),F(1),F(-5)):
                x=h*lift
                self.assertEqual(s.character_turn(k,D,h),(x-s.local_fraction(x,2)-s.local_fraction(x,3))%1)
            D2,k2,_=s.pack((*residues,0),(*moduli,29))
            self.assertEqual(F(k,D),F(k2,D2))
            self.assertEqual(s.unpack(16*k%D,moduli),tuple(16*v%q for v,q in zip(residues,moduli)))
    def test_clocks(self):
        for p in (5,7,11,13,17,19,23,29,31):
            self.assertEqual(s.norm_clock(p),p-(1 if p%3==1 else -1))
        self.assertEqual(s.order(16,23),11)
        self.assertEqual(s.order(16,29),7)
    def test_counterexample_migration(self):
        for m in range(2,9):
            for x in range(m):
                for y in range(m):
                    v=(-x)%m;w=(v-y)%m
                    self.assertEqual((x+y+w)%m,0)

class ResonanceTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(r.pair_word(25),(29,(2,1),19))
        self.assertEqual(r.pair_word(27),(31,(1,2),41))
        self.assertEqual(r.odd_step(29),(11,3))
    def test_uniqueness_gap(self):
        for a in range(1,12):
            for b in range(1,12):
                g=r.swap_fixed_gap(a,b)
                if g.denominator==1 and g>0:
                    self.assertEqual((a,b,g),(2,1,2))
    def test_family(self):
        for c in range(2,1000,2):
            (x,y),(u,v)=r.pair_family(c)
            self.assertEqual(r.pair_word(x)[:2],(u,(2,1)))
            self.assertEqual(r.pair_word(y)[:2],(v,(1,2)))
            self.assertEqual(v-u,2)
            self.assertEqual(F(u+7,x+7),F(9,8))
    def test_runway(self):
        for v in range(1,60):
            for odd in (1,3,5,7):
                c=2**v*odd;x,y=8*c-7,8*c-5
                for _ in range(r.pair_depth(c)):
                    x,wa,_=r.pair_word(x);y,wb,_=r.pair_word(y)
                    self.assertEqual((wa,wb,y-x),((2,1),(1,2),2))
                self.assertNotEqual((r.pair_word(x)[1],r.pair_word(y)[1]),((2,1),(1,2)))
    def test_birth_chart(self):
        for x in range(1,10000,2):
            t,i=r.birth_chart(x)
            self.assertEqual(t,s.birth(x))
            self.assertEqual(r.unchart(t,i),x)
            y,a=r.odd_step(x)
            u,j,b=r.chart_edge(t,i)
            self.assertEqual((r.unchart(u,j),b),(y,a))
    def test_unique_exact_plus_four(self):
        self.assertEqual([x for x in range(1,30000,2) if r.pair_word(x)[0]==x+4],[25,27])
    def test_27_record(self):
        vals=[len(r.collatz(x))-1 for x in range(1,32)]
        self.assertEqual(vals[26],111)
        self.assertEqual(vals[30],106)
        self.assertEqual(max(vals[:26]),23)
        self.assertEqual(r.collatz(27)[5:],r.collatz(31))

class GeneralWordTests(unittest.TestCase):
    def test_affine_and_adjacent_swap(self):
        from itertools import product
        for l in range(2,6):
            for w in product(range(1,4),repeat=l):
                B,S=r.word_affine(w)
                x,m=r.word_cylinder(w)
                if x==0: x+=m
                z=x
                for a in w:
                    z,b=r.odd_step(z)
                    self.assertEqual(a,b)
                self.assertEqual(z,(3**l*x+B)//2**S)
                for i in range(l-1):
                    if w[i]==w[i+1]: continue
                    g,v=r.adjacent_swap_gap(w,i)
                    C,_=r.word_affine(v)
                    self.assertEqual(C-B,3**(l-i-2)*2**sum(w[:i])*(2**w[i+1]-2**w[i]))
                    if g.denominator==1 and g>0:
                        vg=s.valuation(g.numerator,2);v3=s.valuation(g.numerator,3)
                        self.assertEqual(vg,sum(w[:i])+min(w[i],w[i+1]))
                        self.assertEqual(v3,l-i-2+s.valuation(2**abs(w[i]-w[i+1])-1,3))
                        if vg==1 and v3==0: self.assertEqual((l,i,w,g),(2,0,(2,1),2))
                        y=x+int(g);u=y
                        for a in v:
                            u,b=r.odd_step(u)
                            self.assertEqual(a,b)
                        self.assertEqual(u-z,g)
