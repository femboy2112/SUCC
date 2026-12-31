from collections import Counter
from dataclasses import replace
from fractions import Fraction as F
from itertools import product
import random
import unittest

from observational_succ.duck_bbp import forcing, tail_interval
from observational_succ.talisman_existential import convolution
from observational_succ.talisman_origin_transversality import dyadic_atlas, dyadic_current
from observational_succ.talisman_selector_coercivity import compression, charge_bound
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_riemann_zappa import (
    frame_current, first_split, shell_weight, determinant_cut,
    horizon_atlas, native_atlas, epoch_dirichlet,
)


def direct(labels,L,M,H):
    """Independent slow reference: modular equality at EVERY cut, no v2."""
    d=M.bit_length()-1
    B=len(labels)
    signed=[[F(0)]*L for _ in range(d)]
    tv=[[F(0)]*L for _ in range(d)]
    charges=[F(0)]*(d+1)
    norm=F(2,B*L)
    for c in range(0,B,L):
        for a in range(c,c+L):
            for b in range(a+H+1,c+L):
                v=[2**j * int((labels[b]-labels[a]) % (2**j) == 0)
                   for j in range(d+1)]
                for j,z in enumerate(v):
                    charges[j]+=norm*z
                for j,(x,y) in enumerate(zip(v,v[1:])):
                    signed[j][b-a]+=norm*(y-x)
                    tv[j][b-a]+=norm*abs(y-x)
    return tuple(charges),tuple(map(tuple,signed)),tuple(map(tuple,tv))


class RiemannZappaTests(unittest.TestCase):
    def test_frame_deformation_and_cocycle(self):
        pairs=((1,2),(1,3),(2,3))
        a={1:"x",2:"x",3:"z"}
        b={1:0,2:1,3:1}
        c={1:"q",2:"r",3:"s"}
        ab=frame_current(a,b,pairs)
        bc=frame_current(b,c,pairs)
        ac=frame_current(a,c,pairs)
        self.assertEqual(tuple(x[-1] for x in ab),(-1,0,1))
        self.assertEqual(tuple(x[-1]+y[-1] for x,y in zip(ab,bc)),
                         tuple(x[-1] for x in ac))
        self.assertEqual(sum(x[-1] for x in ab),0)
        self.assertEqual(sum(abs(x[-1]) for x in ab),2)
        self.assertTrue(all(not x[-1] for x in frame_current(a,{1:4,2:4,3:5},pairs)))
        self.assertEqual(tuple(x[-1] for x in frame_current(b,a,pairs)),
                         tuple(-x[-1] for x in ab))
        with self.assertRaises(ValueError):frame_current(a,{1:0},pairs)
        with self.assertRaises(ValueError):frame_current(a,b,((1,4),))
        with self.assertRaises(ValueError):frame_current(a,b,pairs+pairs)

    def test_all_words_and_neutral_convolutions(self):
        # PE convolution on Z followed by folding mod q is the group-ring
        # cross-current, not an unmarked product of actual histories.
        for a,b in product(range(16),repeat=2):
            depth=4;cut=first_split(a,b,depth)
            prev=0;abs_total=0
            for j in range(1,depth+1):
                q=2**j
                atom=((a%q,1),)
                uniform=tuple((x,-F(1,q)) for x in range(q))
                folded,journal=convolution(atom+uniform,((-(b%q),1),))
                coeff=q*sum((v for x,v in folded if x%q==0),F(0))
                self.assertEqual(sum(v for _,v in folded),0)
                self.assertEqual(len(journal),q+1)
                shell=shell_weight(cut,j,depth)
                self.assertEqual(shell,coeff-prev)
                abs_total+=abs(shell)
                prev=coeff
            self.assertEqual(prev,16*int(a==b)-1)
            self.assertEqual(abs_total,2**min(cut,depth)-1)

    def test_exhaustive_short_and_long_domains(self):
        for labels in product((0,1,2,8),repeat=4):
            for H in (0,1,2,3):
                a=horizon_atlas(labels,4,16,H,start=17)
                v,sh,tv=direct(labels,4,16,H)
                self.assertEqual((a.charges,a.lag_shells(),a.lag_variation()),(v,sh,tv))
                self.assertEqual(a.variation,a.charges[:-1])
                self.assertEqual(a.lag_dirichlet(0),a.terminal-a.mu)
                self.assertEqual(a.lag_dirichlet(0,variation=True),a.total_variation)
                self.assertEqual(a.pairs,tuple((17+i,17+j,first_split(labels[i],labels[j],4))
                                               for i in range(4) for j in range(i+H+1,4)))
                self.assertLessEqual(a.total_variation,a.variation_bound)
                self.assertGreaterEqual(a.renormalized_excess,0)

    def test_hostile_and_fresh_random(self):
        rng=random.Random(31807)
        fixtures=[(0,)*64,tuple(range(16))*4,tuple(8*(i%2) for i in range(64)),
                  tuple((i*i)%16 for i in range(64))]
        fixtures += [tuple(rng.randrange(256) for _ in range(64)) for _ in range(28)]
        for W in fixtures:
            M=256 if max(W)>=16 else 16
            a=horizon_atlas(W,16,M,3)
            v,sh,tv=direct(W,16,M,3)
            self.assertEqual((a.charges,a.lag_shells(),a.lag_variation()),(v,sh,tv))
            self.assertEqual((a.charges,a.signed),dyadic_atlas(W,16,M,3)[:2])
            self.assertLessEqual(a.total_variation,a.variation_bound)
            self.assertGreaterEqual(a.renormalized_excess,0)
            # Uniform translation of the same cyclic word chart preserves equality at every cut.
            z=horizon_atlas(tuple((w+7)%M for w in W),16,M,3)
            self.assertEqual((a.pairs,a.charges),(z.pairs,z.charges))
            self.assertLessEqual(abs(a.lag_dirichlet(2)),a.lag_dirichlet(2,variation=True))
        hot=horizon_atlas((0,)*64,16,16,3)
        self.assertEqual(hot.total_variation,15*hot.mu)
        distinct=horizon_atlas(tuple(range(16)),16,16,0)
        self.assertEqual(distinct.terminal,0)
        self.assertGreater(distinct.total_variation,distinct.mu)
        # Equal endpoint equality masks do not make intervening crossings vanish.
        self.assertNotEqual(tuple(x[-1] for x in frame_current(
            {1:0,2:0},{1:0,2:1},((1,2),))),(0,))

    def test_native_full_carry_and_independent_fraction(self):
        for m in (6,8,9):
            a=native_atlas(m)
            W=tuple(w.residue for w in a.words)
            self.assertEqual(a.raw.charges,dyadic_atlas(W,a.raw.L,a.raw.M,a.raw.H)[0])
            self.assertEqual(a.raw.lag_shells(),direct(W,a.raw.L,a.raw.M,a.raw.H)[1])
            u=F(0);nmax=a.tower[-1].n;seen={}
            for n in range(1,nmax+1):
                r=F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
                self.assertEqual(r,forcing(n))
                u=16*u+r;seen[n]=u
            for w,q,iv,branch in zip(a.words,a.completed,a.completion_intervals,a.branches):
                self.assertEqual(F(w.scaled,w.D),seen[w.clock])
                self.assertEqual(F(a.raw.M)*seen[w.clock]//1,w.quotient)
                self.assertEqual(branch.word,w.residue)
                lo,hi=tail_interval(w.clock,18)
                # Independent local tail bracket and the single transported bracket
                # overlap and both certify the same quotient.
                self.assertLessEqual(max(iv[0],seen[w.clock]+lo),min(iv[1],seen[w.clock]+hi))
                self.assertEqual((a.raw.M*(seen[w.clock]+lo))//1,q)
                self.assertEqual((a.raw.M*(seen[w.clock]+hi))//1,q)
            for n,b,cut in a.raw.pairs:
                self.assertEqual(determinant_cut(a.words[n-a.raw.B],a.words[b-a.raw.B]),cut)
            # Compare native TO shells from the actual future histograms.
            d=a.raw.depth;tot=[F(0)]*d
            for i,w in enumerate(a.words):
                end=(i//a.raw.L+1)*a.raw.L
                hist=Counter(W[i+a.raw.H+1:end])
                row=dyadic_current(hist,w.D,w.remainder,a.raw.M,a.raw.L)
                for j,z in enumerate(row):tot[j]+=z[-2]*F(2*a.raw.M,a.raw.B*a.raw.L)
            self.assertEqual(tuple(tot),a.raw.signed)
            # Independent parent CS score dominates total pair variation via the new bridge.
            B,L,M,H=a.raw.B,a.raw.L,a.raw.M,a.raw.H
            score=max(compression([F(w.scaled%w.D,w.D) for w in a.words[c:c+L]],M)
                      for c in range(0,B,L))
            self.assertLessEqual(a.raw.total_variation,d*(charge_bound(score,L,M)+F(M*(2*H+1),L)))

    def test_one_word_seam_can_rotate_horizon_and_same_force_is_not_origin(self):
        # A single one-word seam changes the entire low-bit revelation path.
        a=horizon_atlas((0,127),2,256,0)
        b=horizon_atlas((0,128),2,256,0)
        self.assertEqual(a.pairs[0][-1],1)
        self.assertEqual(b.pairs[0][-1],8)
        self.assertEqual(a.terminal,b.terminal)
        self.assertGreater(b.total_variation,a.total_variation)
        n=native_atlas(5)
        rows=list(n.tower)
        # Same four taps at every clock but a different initial entry.  This
        # is a hypothetical comparison tape, not the authentic zero.
        shifted=[replace(t,scaled=t.scaled+t.D*16**t.n) for t in rows]
        self.assertTrue(all(F(b.scaled,b.D)==16*F(a.scaled,a.D)+b.force
                            for a,b in zip(shifted,shifted[1:])))
        self.assertEqual(tuple(t.scaled%t.D for t in shifted),
                         tuple(t.scaled%t.D for t in rows))
        with self.assertRaises(ValueError):native_atlas(5,tower=shifted)

    def test_mutations_and_epoch_weights(self):
        a=native_atlas(5);b=native_atlas(6)
        self.assertEqual(epoch_dirichlet((a.raw,b.raw),2,1),
                         a.raw.lag_dirichlet(1)/32**2+b.raw.lag_dirichlet(1)/64**2)
        self.assertEqual(epoch_dirichlet((a.raw,b.raw),0,0,variation=True),
                         a.raw.total_variation+b.raw.total_variation)
        for idx,field,value in ((0,"scaled",1),(7,"scaled",a.tower[7].scaled+a.tower[7].D),
                                (4,"taps",tuple(reversed(a.tower[4].taps)))):
            rows=list(a.tower);rows[idx]=replace(rows[idx],**{field:value})
            with self.assertRaises(ValueError):native_atlas(5,tower=rows)
        with self.assertRaises(ValueError):native_atlas(5,tower=a.tower[:-1])
        with self.assertRaises(ValueError):epoch_dirichlet((b.raw,a.raw))
        with self.assertRaises(ValueError):horizon_atlas((0,1,2),2,16,0)
        with self.assertRaises(ValueError):horizon_atlas((16,0),2,16,0)
        with self.assertRaises(ValueError):horizon_atlas((0,0),2,16,2)
        with self.assertRaises(ValueError):a.raw.lag_dirichlet(0.5)

if __name__ == "__main__":
    unittest.main()
