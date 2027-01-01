"""Exact arithmetic controls; geometry uses the named classical theorems."""
from collections import defaultdict
from dataclasses import replace
from fractions import Fraction as Q
from itertools import product
from math import prod
import random
import unittest

from observational_succ import klein_collatz as K
from observational_succ.black_sun_collatz import defect_cocycle, shortcut_step
from observational_succ.ascensio_observers import first_birth
from observational_succ.cucc import Context, CouplingSheet


class QuarticaTests(unittest.TestCase):
    def setUp(self):
        self.context = Context("all_positive_integer_seed_classes", "2026-12-27", "marked-shortcut")

    def test_farey_map_and_fan(self):
        vertices, edges, faces = K.farey_map()
        self.assertEqual((len(vertices), len(edges), len(faces)), (24, 84, 56))
        self.assertEqual(len(vertices)-len(edges)+len(faces), -4)
        self.assertTrue(all(sum(v in edge for edge in edges)==7 for v in vertices))
        self.assertTrue(all(sum(set(edge)<=set(face) for face in faces)==2 for edge in edges))
        infinity = K.canonical_vertex(1, 0)
        neighbors = {v if u==infinity else u for u, v in edges if infinity in (u,v)}
        self.assertEqual(neighbors, {K.canonical_vertex(r, 1) for r in range(7)})
        fan = {tuple(sorted((K.canonical_vertex(r,1), K.canonical_vertex((r+1)%7,1)))) for r in range(7)}
        self.assertEqual(fan, {edge for edge in edges if set(edge)<=neighbors})
        self.assertNotEqual(K.canonical_vertex(1,0), K.canonical_vertex(2,0))

    def test_paid_refinement_and_unpaid_mutants(self):
        checks = 0
        for n in range(6):
            coarse = K.tower_modulus(n)
            fine = 6*coarse
            for r in range(fine):
                expected = shortcut_step(r+fine)%coarse
                self.assertEqual(K.refined_step(r, fine, coarse), expected)
                if n:
                    self.assertEqual(expected%(coarse//6), K.refined_step(r%coarse,coarse,coarse//6))
                checks += 1
        self.assertEqual(checks,391902)
        self.assertEqual(1%7,8%7)
        self.assertNotEqual(shortcut_step(1)%7,shortcut_step(8)%7)
        with self.assertRaises(ValueError): K.refined_step(1,7,7)

    def test_word_matrix_full_carry(self):
        for n in range(10):
            for bits in product((0,1), repeat=n):
                mark = K.WordMark(bits)
                m,k,b = defect_cocycle(list(bits))
                self.assertEqual(mark.matrix,(3**k,b,0,2**m))
                self.assertEqual(K.WordMark(bits[:n//2]).then(K.WordMark(bits[n//2:])),mark)
        self.assertTrue(K.WordMark((0,1)).conjugate_basis_certificate())
        # Two legal words having same rank and length need not have the same carry.
        self.assertNotEqual(K.WordMark((0,1)).carry,K.WordMark((1,0)).carry)

    def test_inverse_tree(self):
        levels, edges = K.inverse_tree(14)
        self.assertEqual([len(x) for x in levels],[1,1,1,1,2,3,4,5,6,8,12,18,24,31,39])
        self.assertEqual(len(edges),155)
        for x,y,b,d in edges:
            self.assertEqual((shortcut_step(x),x%2),(y,b))
            states,_ = K.literal_history(x,d)
            self.assertEqual(states[-1],1)
            self.assertNotIn(1,states[:-1])
        # Independent forward first-hit census exhausts the bounded inverse tree.
        ceiling=2**14
        reached = set()
        for x in range(1,ceiling+1):
            states,_ = K.literal_history(x,14)
            if 1 in states: reached.add(x)
        self.assertEqual(reached,{x for level in levels for x in level})

    def test_prime_seam_exact_pullback(self):
        bank = K.PrimeSeam(8*3*5,7,11)
        lefts,rights = defaultdict(set),defaultdict(set)
        rows=[]
        for x in range(1,bank.modulus+1):
            l=K.report(x,3,bank,self.context,"low")
            r=K.report(x,3,bank,self.context,"high")
            key=(l.word,l.shared)
            lefts[key].add(l)
            rights[key].add(r)
            rows.append((x,l,r))
        self.assertEqual(sum(len(lefts[k])*len(rights[k]) for k in lefts),bank.modulus)
        for k in lefts:
            for l,r in product(lefts[k],rights[k]):
                x=K.sew_reports(l,r)
                self.assertEqual(K.report(x,3,bank,self.context,"low"),l)
                self.assertEqual(K.report(x,3,bank,self.context,"high"),r)
        # Native CUCC sheet = attained image, not the cartesian product.
        sheet=CouplingSheet(self.context,tuple(rows))
        self.assertEqual(len(sheet.edges),bank.modulus)
        self.assertGreater(len(set(l for _,l,_ in rows))*len(set(r for _,_,r in rows)),bank.modulus)

    def test_prime_seam_holdouts_and_forgery(self):
        bank=K.PrimeSeam(2**10*3**2*5,49,11*13*17)
        rng=random.Random(0xCA1157)
        for _ in range(300):
            seed=rng.randrange(1,10**35);m=rng.randrange(1,11)
            l=K.report(seed,m,bank,self.context,"low")
            r=K.report(seed,m,bank,self.context,"high")
            witness=K.sew_reports(l,r)
            self.assertEqual(witness%bank.modulus,seed%bank.modulus)
        l=K.report(3,4,bank,self.context,"low")
        r=K.report(3,4,bank,self.context,"high")
        with self.assertRaises(ValueError): K.sew_reports(l,replace(r,context=Context("different","v","b")))
        with self.assertRaises(ValueError): replace(r,private=r.private[:-1]+((r.private[-1]+1)%bank.high,))
        with self.assertRaises(ValueError): replace(l,word=(1-l.word[0],)+l.word[1:])
        with self.assertRaises(ValueError): K.sew_reports(l,K.report(1,4,bank,self.context,"high"))
        with self.assertRaises(ValueError): K.report(3,11,bank,self.context,"low")
        # Finite witness does not identify a selected seed.
        self.assertEqual(K.report(3+bank.modulus,4,bank,self.context,"low"),l)
        self.assertEqual(K.report(3+bank.modulus,4,bank,self.context,"high"),r)

    def test_seven_affine_obstruction_and_lift(self):
        group=K.affine_group_mod(7)
        self.assertEqual(group,{(a,b) for a in range(1,7) for b in range(7)})
        self.assertEqual(sum(a in (1,2,4) for a,b in group),21)
        self.assertEqual(len(K.affine_group_mod(49)),49*42)
        for d in range(1,8):
            u=K.seven_log_two(d);m=7**d;order=6*7**(d-1)
            self.assertEqual(pow(3,u,m),2)
            self.assertLess(u,order)
            self.assertEqual(pow(3,order,m),1)
            self.assertNotEqual(pow(3,order//2,m),1)
            self.assertNotEqual(pow(3,order//3,m),1)
            if d>1:
                self.assertNotEqual(pow(3,order//7,m),1)
                self.assertEqual(u%(order//7),K.seven_log_two(d-1))
            for k,n in product(range(13),repeat=2):
                self.assertEqual((pow(3,k,m)-pow(2,n,m))%m==0,(k-u*n)%order==0)
        # Same rank/slope clock closure is not affine closure.
        mark=K.WordMark((1,1,0,0))
        self.assertEqual(K.affine_word_mod(mark,7),(1,6))
        self.assertEqual(K.literal_history(3,4)[0],(3,5,8,4,2))

    def test_quadratic_cucc_and_full_group_seam(self):
        signs={K.slope_triad(m,k) for m,k in product(range(12),repeat=2)}
        self.assertEqual(signs,{(a,a*b,b) for a,b in product((-1,1),repeat=2)})
        for i,j in ((0,1),(0,2),(1,2)):
            self.assertEqual({(s[i],s[j]) for s in signs},set(product((-1,1),repeat=2)))
        group=K.affine_group_mod(5*7*11)
        slopes={a for a,b in group}
        self.assertEqual(len(slopes),120)
        self.assertEqual(len(group),46200)
        self.assertEqual({(a%5,a%7,a%11) for a in slopes},
                         {(a,b,c) for a,b,c in product(range(1,5), range(1,7), range(1,11))
                          if K.quadratic_sign(a,5)*K.quadratic_sign(c,11)==K.quadratic_sign(b,7)})
        # Equal slope/signs do not determine carry.
        a,b=K.WordMark((0,1)),K.WordMark((1,0))
        self.assertEqual(a.matrix[0],b.matrix[0])
        self.assertNotEqual(a.carry,b.carry)

    def test_bounded_talisman_carry_recovery(self):
        for m in range(11):
            for bits in product((0,1),repeat=m):
                k=sum(bits);mark=K.WordMark(bits)
                lo,hi=K.carry_interval(m,k)
                self.assertTrue(lo<=mark.carry<=hi)
                self.assertEqual(K.decode_carry(m,k,mark.carry),mark)
                modulus=hi-lo+1
                self.assertEqual(K.recover_carry(m,k,mark.carry%modulus,modulus),mark)
        word=K.WordMark((0,1,0,1,1,0))
        residue=next(r for r in range(385)
                     if all(r%p==K.talisman_port(4,p,1,word.carry) for p in (5,7,11)))
        self.assertEqual(K.recover_carry(6,3,residue,385),word)
        with self.assertRaises(ValueError): K.recover_carry(8,3,10,385)
        with self.assertRaises(ValueError): K.decode_carry(3,2,6)

    def test_borwein_exact_inclusion_exclusion(self):
        # Independent box-spline upper-tail computation.
        for m in range(2,41):
            widths=(Q(1),Q(2,3),Q(2,m))
            excess=Q(1,m)-Q(1,6)
            tail=Q(0)
            for choice in product((0,1),repeat=3):
                z=max(Q(0),excess-sum(w*b for w,b in zip(widths,choice)))
                tail += (-1)**sum(choice)*z**3
            loss=2*tail/(6*prod(widths))
            self.assertEqual(K.borwein_deficit(m),loss)
            if m<6:
                order=2/excess
                self.assertEqual(loss,2*m/order**3)
            else: self.assertEqual(loss,0)

    def test_native_gamma_and_talisman_ports(self):
        rng=random.Random(7)
        M=8*3*5*49*11*13
        for _ in range(80):
            values=tuple(rng.randrange(-10**6,10**6) for i in range(7))
            for s in (-3,-1,0,1,4):
                got=K.gamma_port(values,s,M)
                self.assertEqual(K.gamma_port(got,-s,M),tuple(x%M for x in values))
                for m in (8,3,5,49,11,13):
                    self.assertEqual(tuple(x%m for x in got),K.gamma_port(tuple(x%m for x in values),s,m))
        for p,d in ((3,1),(5,1),(7,1),(7,2),(11,1),(13,1),(19,1),(29,1)):
            t=first_birth(p,d)
            for x in (-12345,-1,0,1,12345):
                self.assertEqual(K.talisman_port(t,p,d,x),x%p**d)
            with self.assertRaises(ValueError): K.talisman_port(t-1,p,d,1)
        self.assertEqual(first_birth(7),first_birth(13))


if __name__=="__main__":
    unittest.main()
