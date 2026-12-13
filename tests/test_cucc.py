"""Focused exact CUCC controls; no whole-repository or asymptotic claim."""
from fractions import Fraction as Q
from itertools import product
import unittest

from observational_succ.cucc import (Affine, Context, CouplingSheet, actual_word,
                                     branch, recover_prefix, residue, word_map, word_seed)


class CuccTests(unittest.TestCase):
    def test_collatz_group_generators(self):
        a, b = branch(1), branch(2)
        half = b.after(a.inverse())
        self.assertEqual(half, Affine(Q(1,2), Q(0)))
        two = half.inverse()
        B = two.after(a)
        self.assertEqual(B, Affine(Q(3), Q(1)))
        t = two.after(B).after(half).after(B.inverse())
        self.assertEqual(t, Affine(Q(1), Q(1)))
        three = t.inverse().after(B)
        self.assertEqual(three, Affine(Q(3), Q(0)))
        for r, s in product(range(-4,5), repeat=2):
            d = Affine(Q(2)**r * Q(3)**s, Q(0))
            self.assertEqual(d.after(t).after(d.inverse()), Affine(Q(1), d.slope))

    def test_exact_word_and_memory(self):
        for m in range(6):
            for w in product(range(1,5), repeat=m):
                seed = word_seed(w)
                K = sum(w)
                for lift in (0, 1, 3):
                    x = seed + lift*2**(K+1)
                    observed, endpoint = actual_word(x,m)
                    self.assertEqual(observed,w)
                    self.assertEqual(endpoint,word_map(w)(x))
                    self.assertEqual(endpoint % 3**m,residue(word_map(w).offset,m))
                for k in range(m+1):
                    y = residue(word_map(w).offset,m)
                    self.assertEqual(recover_prefix(y,w[k:],k),residue(word_map(w[:k]).offset,k))
                # An independent direct integer numerator, not affine composition.
                C = sum(3**(m-1-j)*2**sum(w[:j]) for j in range(m))
                self.assertEqual(word_map(w),Affine(Q(3**m,2**K),Q(C,2**K)))

    def test_actual_seed_holdout(self):
        for x in range(1, 2000, 2):
            w, y = actual_word(x,7)
            self.assertEqual(x % 2**(sum(w)+1),word_seed(w))
            self.assertEqual(y,word_map(w)(x))

    def test_same_marginal_collatz_worlds(self):
        words = ((1,2),(2,1),(2,2),(1,3))
        rows = tuple((word_seed(w),sum(w),residue(word_map(w).offset,1)) for w in words)
        ctx = Context('positive odd seeds','1','K and ternary digit')
        sheet = CouplingSheet(ctx,rows)
        self.assertEqual(sheet.edges,frozenset(product((3,4),(1,2))))
        self.assertEqual(sheet.cycle_rank(),1)
        law1 = sheet.joint(ctx,{r[0]:Q(1,2) if (r[1],r[2]) in ((3,1),(4,2)) else 0 for r in rows})
        law2 = sheet.joint(ctx,{r[0]:Q(1,2) if (r[1],r[2]) in ((3,2),(4,1)) else 0 for r in rows})
        self.assertNotEqual(law1,law2)
        self.assertEqual(sheet.signed_marginals(law1),sheet.signed_marginals(law2))
        self.assertTrue(sheet.invisible({e:law1[e]-law2[e] for e in sheet.edges}))
        self.assertEqual(CouplingSheet(ctx,rows[:-1]).cycle_rank(),0)
        self.assertEqual(CouplingSheet(ctx,tuple((r[0],w,r[2]) for r,w in zip(rows,words))).cycle_rank(),0)
        with self.assertRaises(ValueError):
            sheet.joint(Context('other source','1','K and ternary digit'),{r[0]:Q(1,4) for r in rows})
        with self.assertRaises(ValueError):
            sheet.joint(ctx,{r[0]:.25 for r in rows})

    def test_all_small_supports(self):
        ctx = Context('finite candidate table','1','paired')
        edges = tuple(product(range(3),range(3)))
        for mask in range(1,1<<len(edges)):
            rows = tuple((i,*e) for i,e in enumerate(edges) if mask >> i & 1)
            sheet = CouplingSheet(ctx,rows)
            # Independent exact rational elimination on the unsigned incidence.
            cols = tuple(sheet.edges)
            vertices = {(0,s) for s,f in cols} | {(1,f) for s,f in cols}
            M = [[Q(v==(0,s) or v==(1,f)) for s,f in cols] for v in vertices]
            rank = 0
            for j in range(len(cols)):
                pivot = next((i for i in range(rank,len(M)) if M[i][j]),None)
                if pivot is None:
                    continue
                M[rank],M[pivot] = M[pivot],M[rank]
                p = M[rank][j]
                M[rank] = [x/p for x in M[rank]]
                for i in range(rank+1,len(M)):
                    q = M[i][j]
                    M[i] = [a-q*b for a,b in zip(M[i],M[rank])]
                rank += 1
            self.assertEqual(sheet.cycle_rank(),len(cols)-rank)

    def test_reject_mutants(self):
        with self.assertRaises(ValueError):
            branch(0)
        with self.assertRaises(ValueError):
            actual_word(-1,4)
        with self.assertRaises(ValueError):
            recover_prefix(0,(1,),1)
        with self.assertRaises(ValueError):
            residue(Q(1,3),2)
        # All-one moving seed prefixes, not a fixed positive nonterminating orbit.
        for m in range(1,30):
            self.assertEqual(word_seed((1,)*m),2**(m+1)-1)


if __name__ == '__main__':
    unittest.main()
