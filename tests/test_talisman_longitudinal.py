"""Hostile and exact controls for the longitudinal research gate."""
import unittest
from collections import Counter
from fractions import Fraction as F
from math import log,pi

from observational_succ.talisman_overlap import Overlap,certified_bank,charge
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_tensor import source_states,pressure
from observational_succ.talisman_longitudinal import (
    tent,bernoulli,green_tent,alias_weights,flow,telescope,rank_energy,
    duplicated_word,cyclic_words,
)


class LongitudinalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o=Overlap.replay(certified_bank(1024))

    def test_green_and_subdivision_exact_at_seams(self):
        for m in (4,16,256):
            for x in (F(-1,7),F(0),F(1,16),F(1,16)+F(2,16*m),F(31,33),F(5)):
                self.assertEqual(tent(x,m),green_tent(x,m))
                self.assertEqual(sum(bernoulli((x+j)/16) for j in range(16)),bernoulli(x)/16)
                self.assertEqual(tent(16*x,m),sum(tent(x-F(j,16),16*m) for j in range(16)))
                for delta in (F(0),F(1,123),F(-3,127)):
                    self.assertEqual(tent(16*x+delta,m),
                        sum(tent(x-(j-delta)/16,16*m) for j in range(16)))
                w=alias_weights(x.numerator,x.denominator,m)
                self.assertEqual(sum(w),32*x.denominator*tent(16*x,m))
                self.assertEqual(tuple(F(v,32*x.denominator) for v in w),
                                 tuple(tent(x-F(j,16),16*m) for j in range(16)))

    def test_native_flow_and_wrong_entry(self):
        o=self.o;H=4
        control=literal_force_lock(o,256,1024//8)
        for tape in (source_states(o),control.scaled):
            rows=tuple(flow(o,m,H,scaled=tape) for m in (4,64,1024))
            for m,row in zip((4,64,1024),rows):
                self.assertEqual(row.force_mismatch_count,0)
                self.assertEqual(row.coarse,pressure(o,m,H,scaled=tape).tensor.tt)
                self.assertEqual(row.fine,pressure(o,16*m,H,scaled=tape).tensor.tt)
                self.assertLessEqual(abs(row.error),row.bound)
            self.assertEqual(sum(telescope(rows)),rows[-1].fine)
        # Same force, historically legal wrong entry. Concentrated zero alias.
        locked=flow(o,16,H,scaled=control.scaled)
        self.assertGreater(locked.fine,F(1,2))
        self.assertGreater(locked.imbalance,F(1,4))
        altered=list(control.scaled);altered[1]+=o.Q
        self.assertEqual(flow(o,16,H,scaled=altered).force_mismatch_count,2)

    def test_rank_energies_and_ordinal_time_distinction(self):
        o=self.o;weights=tuple(range(1,len(o.ports)+1))
        labels=charge(o,16).bins
        R=rank_energy(o,labels,weights)
        C=Counter(labels)
        exact=sum(F(c,o.N)*sum((F(1,j) for j in range(2,c+1)),F(0)) for c in C.values())
        self.assertEqual(R.harmonic,exact)
        self.assertGreaterEqual(R.rank,R.chronological)
        self.assertGreater(R.stretch,0)
        self.assertLessEqual(float(R.square_rank),pi*pi/6)
        # Uniform singleton and complete collapse calibrations.
        S=rank_energy(o,tuple(range(o.N)),weights)
        self.assertEqual((S.rank,S.chronological,S.square_rank),(0,0,0))
        C=rank_energy(o,(0,)*o.N,weights)
        self.assertEqual(C.rank,C.chronological)
        self.assertEqual(C.stretch,0)

    def test_duplicate_blocks_entropy_vs_short_return(self):
        for d in (1,2,3):
            s,L,z=duplicated_word(d);M=16**d
            before=cyclic_words(s,d);after=cyclic_words(z,d)
            self.assertEqual(len(set(before)),M)
            C=Counter(after)
            tv=F(sum(abs(C[j]-2) for j in range(M)),4*M)
            self.assertLessEqual(tv,F(d-1,L))
            exact_pairs=sum(after[i]==after[i+L] for i in range(0,len(z),2*L)
                            for i in range(i,i+L-d+1))
            self.assertGreaterEqual(exact_pairs,F(M*(L-d+1),L))
            deficit=sum(c*log(c/2) for c in C.values())/(2*M)
            self.assertGreaterEqual(deficit,-1e-12)


if __name__=="__main__":unittest.main()
