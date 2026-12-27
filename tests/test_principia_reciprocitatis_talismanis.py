import unittest
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
from dataclasses import replace
import importlib.util
import sys
import random
P=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_reciprocitatis_talismanis/reciprocal.py"
s=importlib.util.spec_from_file_location("test_reciprocal",P)
R=importlib.util.module_from_spec(s);sys.modules[s.name]=R;s.loader.exec_module(R)

class Reciprocity(unittest.TestCase):
    def test_frobenius_tori(self):
        for f in (R.F11,R.F13):
            _,_,z,u=R.clocks(f)
            self.assertEqual(len({f.pow(u,k) for k in range(24)}),24)
            for k in range(24):
                a=f.pow(u,k)
                self.assertEqual(f.pow(a,f.p),f.conj(a))
                self.assertEqual(f.pow(a,f.p),f.pow(u,k*f.p))
                self.assertEqual(R.reduction(R.galois(R.DT.zeta(k),f.p),f.p),f.conj(a))
                self.assertEqual(R.galois(R.galois(R.DT.zeta(k),11),13),R.DT.zeta(-k))
            for i,j in product(range(12),repeat=2):
                a,b=f.pow(z,i),f.pow(z,j)
                self.assertEqual(R.phase_product(f,R.phase_coordinates(f,a),R.phase_coordinates(f,b)),R.phase_coordinates(f,f.mul(a,b)))
            self.assertEqual(len({R.phase_coordinates(f,f.pow(z,k))[0] for k in range(12)}),7)
        xs=[None,*range(11)]
        self.assertEqual(len({R.cayley(x) for x in xs}),12)
        for x in xs:
            self.assertEqual(R.uncayley(R.cayley(x)),x)
            self.assertEqual(R.F11.conj(R.cayley(x)),R.cayley(None if x is None else -x%11))
    def test_actual_native_phase(self):
        for n in range(1,5):
            for w in product(range(1,5),repeat=n):
                rec=R.phase_record(R.GT.mark(w))
                self.assertEqual(R.CA.lift(w).char(),-rec["L"]%24)
                self.assertEqual(rec["L"],3*sum(w)+2*n)
        # Explicit sign loss under squaring, and forbidden local reduction.
        for f in (R.F11,R.F13):
            with self.assertRaises(ValueError):R.reduction(R.DT.reduce24((Q(1,f.p),)),f.p)
    def test_affine_groups_and_carry(self):
        for p,expected in ((11,110),(13,156),(143,8580)):
            g=R.group(p);self.assertEqual(len(g),expected)
            self.assertEqual({c for h,c in g if h==1},set(range(p)))
        self.assertEqual([R.order(R.aff(R.GT.Mark.step(a),11),11) for a in (1,2)],[10,5])
        self.assertEqual([R.order(R.aff(R.GT.Mark.step(a),13),13) for a in (1,2)],[4,6])
        self.assertEqual(len(R.holonomy(R.FR.block_tape(16))),15)
        # Finite word concatenation with direct step-by-step independent replay.
        rng=random.Random(913)
        for _ in range(128):
            w=tuple(rng.randrange(1,18) for _ in range(rng.randrange(1,12)))
            m=R.GT.mark(w)
            for p in (11,13,143):
                h,c=R.aff(m,p)
                for x in (0,1,-1,rng.randrange(p)):
                    y=x
                    for a in w:y=(3*y+1)*pow(2**a,-1,p)%p
                    self.assertEqual(y,(h*x+c)%p)
    def test_hostile_alias(self):
        a,b,m,n=R.root_alias()
        self.assertNotEqual(m.C,n.C)
        self.assertEqual(R.DT.word_anomaly(a)["c"],0)
        self.assertEqual(Q(m.C,m.P-m.H),Q(5,7))
        self.assertEqual(R.DT.loop(b)["x"],1)
        # Strong equal full modular lift and both affine projections alias.
        a,b=(8,128),(128,8)
        m,n=R.GT.mark(a),R.GT.mark(b)
        self.assertEqual(R.CA.lift(a),R.CA.lift(b))
        self.assertEqual(R.aff(m,143),R.aff(n,143))
        self.assertNotEqual(m.C,n.C)
        e=R.DT.event(a,0)
        with self.assertRaises(ValueError):R.marked_polar(replace(e,C=n.C),())
        with self.assertRaises(ValueError):R.DT.marked_seam(0,(e,R.DT.event(b,0),(),()))
    def test_gamma_and_talisman(self):
        row=R.source()
        self.assertEqual(row[0],61)
        rng=random.Random(112513)
        for j in range(24):
            w=tuple(rng.randrange(1,7) for _ in range(rng.randrange(1,7)));q=j-12
            G=R.gamma(w,q,Q(j%5-2,2),Q(2,7))
            p=R.ports(w,q,row)
            self.assertEqual(p["x"],G["record"]["x"])
            self.assertEqual(p["C"],G["record"]["mark"].C)
        self.assertEqual([(R.birth(p,r)) for p,r in [(11,1),(11,2),(11,3),(13,1),(13,2),(13,3)]],[5,16,500,9,22,1374])
        row=R.odd_source(2,2)
        for value in (-10223,-500,0,416,10223):
            self.assertEqual(R.odd_decode(value,10223,2,2,row),value)
        with self.assertRaises(ValueError):R.odd_decode(5,11000,2,2,row)
    def test_gamma_local_specialization(self):
        L=[0,5,13,21,48];v=[R.DT.reduce24((i+1,i-1)) for i in range(len(L))]
        q=Q(1,3);u=R.DT.phase_gamma(L,v,1,Q(2),q)
        for f in (R.F11,R.F13):
            # Independent finite-field lag sum at integer shape 2.
            eta=R.clocks(f)[3]
            for i,y in enumerate(u):
                a=(0,0)
                for j in range(i+1):
                    t=f.mul(f.pow(eta,L[i]-L[j]),R.reduction(v[j],f.p))
                    a=f.add(a,f.mul(f.scalar((i-j+1)*q**(i-j)),t))
                self.assertEqual(a,R.reduction(y,f.p))
        # A fixed phase gauge is not reciprocal-equivariant.
        a=[R.DT.ONE,R.DT.ZERO];x=R.DT.phase_gamma([0,5],a,1,Q(1),q)
        self.assertNotEqual([R.galois(y,11) for y in x],x)
    def test_oscillator(self):
        rng=random.Random(133111)
        for j in range(64):
            w=tuple(rng.randrange(1,10) for _ in range(rng.randrange(1,5)))
            m=R.GT.mark(w)
            a=tuple(sorted((rng.randrange(26),rng.randrange(1,4)) for _ in range(rng.randrange(4))))
            k=(1,11,13,23)[j%4]
            R.oscillator_intertwiner(m,a,j%5-2,k)
            # Color permutation commutes with charge; switched polar colors invert.
            x,z=R.polar_action(m,a,k)
            b=tuple(sorted((i^1,n) for i,n in a))
            y,v=R.polar_action(m,b,k)
            self.assertEqual(y,tuple(sorted((i^1,n) for i,n in x)))
            self.assertEqual(v,R.galois(z,23))
            self.assertEqual(R.DT.V.charge(x),R.DT.V.charge(a))
        root=R.DT.event((2,),0)
        self.assertEqual(root.L1,13)
        self.assertEqual(R.DT.anomaly(root.L1),0)
        self.assertEqual(R.marked_polar(root,())[0],root)
    def test_mixed_dual_orbits(self):
        orbits=R.joint_frequency_orbits()
        self.assertEqual(sorted(map(len,orbits)),[1,10,12,60,60])
        self.assertEqual({R.legendre_pair(*o[0]) for o in orbits if len(o)==60},{-1,1})
        for o in orbits:
            if len(o)==60:self.assertEqual(len({R.legendre_pair(*x) for x in o}),1)
    def test_rank_floors(self):
        self.assertEqual(R.FR.minimum_floor(8,13),11)
        self.assertEqual(R.FR.oily_floor()["floor"],13)
        self.assertEqual(R.FR.minimum_floor(13,21),14)

if __name__=="__main__":unittest.main()
