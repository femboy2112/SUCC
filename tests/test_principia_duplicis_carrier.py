import importlib.util
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import unittest

path=Path(__file__).resolve().parents[1]/"research/2026-12-22/principia_duplicis_carrier/probe.py"
spec=importlib.util.spec_from_file_location("duplicis",path)
c=importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)


class CopyFibreTests(unittest.TestCase):
    def test_actual_product_cosets(self):
        for qs,M in (((9,25),16),((81,25,49),48)):
            w,s,d=c.verify_cosets(qs,M)
            self.assertEqual(w[1]-w[0],M*c.prod(d))

    def test_coprime_chart_mutation(self):
        for qs,M in (((9,81),16),((9,49),16),((3,25),16),((4,25),16)):
            with self.assertRaises(ValueError):
                c.window(qs,M)

    def test_character_aperture(self):
        self.assertEqual(c.chart_orthogonality((9,25),16,1)['orthogonal_pairs'],1)
        for h in (0,3,5,15):
            with self.assertRaises(ValueError):
                c.chart_orthogonality((9,25),16,h)

    def test_fresh_stage_pays_every_base_period(self):
        bank=((3,2),(5,1),(7,1))
        S=c.stage_plan(bank,2,2,8)
        self.assertEqual(S['M']%c.poles.bank_period(bank),0)
        self.assertTrue(all(x>=8 for x in S['periods']))
        for q in S['qs']:
            p,s=next(iter(c.front.factor(q).items()))
            self.assertEqual(s%2,0)
            self.assertTrue(all(s>e for j,e in bank if j==p))
            self.assertEqual(pow(16,S['M'],p),1)

    def test_exact_native_copy_sum_and_mass(self):
        qs=(9,25)
        K,N,_,_=c.window(qs,16)
        U,_=c.front.native(N)
        for n in range(K,N):
            y=U[n]/16%1
            rows=list(c.copies(n,qs,((0,1),),y))
            self.assertEqual(sum(x[-1] for x in rows),1)
            self.assertEqual({x[1] for x in rows},{(0,),(1,)})
            for _,_,W,V,m in rows:
                self.assertEqual((sum(W,Q())+V)%1,y)
                self.assertEqual(m,Q(1,2))
                self.assertEqual(V,(Q(c.front.z(n),16)+(U[n]-c.front.z(n))/16-sum(W,Q()))%1)

    def test_coherent_rank_projection(self):
        qs=(81,25,49,121)
        for n in (16,133,999,1003):
            y=Q(17,31)
            full=Counter()
            for r in c.copies(n,qs,((0,1),(2,3)),y):
                p=c.forget_last(r)
                full[p[:-1]]+=p[-1]
            direct=Counter()
            for r in c.copies(n,qs,((0,1),),y):
                direct[r[:-1]]+=r[-1]
            self.assertEqual(full,direct)

    def test_copy_weight_mutation_and_overlap(self):
        rows=list(c.copies(16,(9,25),((0,1),),Q(2,7)))
        self.assertNotEqual(len(rows),sum(r[-1] for r in rows))
        with self.assertRaises(ValueError):
            list(c.copies(16,(9,25),((0,1),(1,)),Q(2,7)))

    def test_full_vs_proper_marginals_hostile(self):
        for q,d in ((3,1),(5,3),(7,2)):
            for y in ({0:q},{i:1 for i in range(q)},{0:q-1,1:1}):
                full,marg,total=c.exact_joint_controls(q,d,y)
                self.assertTrue(all(len(m)==q**d and set(m.values())=={q} for m in marg))
                self.assertEqual(total,Counter({a:k*q**d for a,k in y.items()}))
                if len(y)<q:
                    self.assertLess(len(full),q**(d+1))
                else:
                    self.assertEqual(len(full),q**(d+1))

    def test_mass_debit_hilbert_hotel(self):
        for N in (9,100,101):
            a=c.finite_mass_audit(N,(lambda n:2*n,lambda n:2*n+1))
            self.assertEqual(a['inside'],N)
            self.assertEqual(a['outside'],N)
            self.assertEqual(a['duplicate_arrivals'],0)
            # If one deletes copy label without separation, duplicate mass.
            b=c.finite_mass_audit(N,(lambda n:n,lambda n:n))
            self.assertEqual(b['duplicate_arrivals'],N)
            self.assertEqual(b['outside'],0)

    def test_wave_evolution_accross_chart(self):
        for q in (9,25,49,81,121):
            for n in range(c.front.birth(q),c.front.birth(q)+100):
                self.assertEqual(c.front.birth_wave(n+1,q),(16*c.front.birth_wave(n,q))%1)


if __name__=="__main__":
    unittest.main()
