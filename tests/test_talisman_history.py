from collections import Counter
from fractions import Fraction as F
import unittest

from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import (
    atom,refine,history,readout_words,rank_split,contact_bound,seam_control,diagonal_packet,
)


class HistoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o=Overlap.replay(certified_bank(1024))

    def test_exhaustive_small_mixed_radix_and_genuine_seam(self):
        L,Q=19,17;hits=0
        for Z in range(-L*Q,L*Q):
            a=atom(Z,L,Q);r=refine(a,L,Q)
            self.assertEqual(r.child,atom(16*Z,L,Q))
            self.assertEqual(r.digit,(16*(Z%(L*Q)))//(L*Q))
            self.assertEqual(r.readout,16*a.complement//L)
            self.assertEqual(r.digit-r.readout,r.seam)
            if r.seam:
                hits+=1
                self.assertLess(F(r.child.complement*Q+r.child.primary,L*Q),F(15,L))
        self.assertGreater(hits,0)
        # Explicit nonzero overflow but zero seam and a true seam.
        self.assertEqual(refine(atom(13*17+16,19,17),19,17).seam,1)
        x=refine(atom(16,19,17),19,17)
        self.assertGreater(x.overflow,0);self.assertEqual(x.seam,0)
        # Primary overflow can be stored, then appear in a later digit
        # without any direct seam. Dropping k from state evolution is wrong.
        y=refine(x.child,19,17)
        self.assertEqual((x.digit,y.digit,x.seam,y.seam),(0,12,0,0))
        self.assertEqual(refine(atom(0,19,17),19,17).digit,0)

    def test_original_and_same_force_refinement(self):
        o=self.o;d=3;M=16**d
        lock=literal_force_lock(o,M,1024//8)
        for tape in (source_states(o),lock.scaled):
            H=history(o,d,scaled=tape)
            self.assertEqual(H.force_mismatches,0)
            self.assertTrue(H.bound.certified)
            for n in (o.start,o.start+1,o.end-d):
                packet=diagonal_packet(o,n,d,scaled=tape)
                self.assertEqual(sum(packet.signed_lanes)*o.L,packet.complement_impulse)
                self.assertEqual(packet.time_atom.winding-packet.depth_atom.winding,packet.winding_overflow)
                self.assertEqual(packet.signed_lanes,diagonal_packet(o,n,d).signed_lanes)
            self.assertEqual(H.internal_diagonals,sum(o.N-k for k in range(1,d+1)))
            for k,row in enumerate(H.words):
                self.assertEqual(row,tuple(16**k*(z%o.D)//o.D for z in tape))
            self.assertLessEqual(len(H.contact_starts),H.bound.max_starts)
            for i,t in enumerate(H.projection_thresholds):
                self.assertEqual(tuple(row[i]-p[i] for row,p in zip(H.words,H.projection_words)),
                                 tuple(int(t>0 and j>=t) for j in range(d+1)))
                self.assertLessEqual(sum(row[i] for row in H.seams),1)
            self.assertEqual(tuple(o.start+i for i,(x,y) in enumerate(zip(H.words[-1],readout_words(H))) if x!=y),H.seam_starts)
        L=history(o,d,scaled=lock.scaled)
        self.assertGreaterEqual(Counter(L.words[-1])[M-1],1024//8+1)
        bad=list(lock.scaled);bad[1]+=o.Q
        self.assertEqual(history(o,d,scaled=bad).force_mismatches,2)
        bad[1]+=1
        with self.assertRaises(ValueError):history(o,d,scaled=bad)

    def test_contact_spacing_positive_control_near_zero(self):
        # Implant an exact near-zero primary-compatible entry in the full
        # finite conductor, not claimed historically admissible.
        o=self.o;Z=list(source_states(o));a=o.start
        Z[0]=(Z[0]//o.D)*o.D+Z[0]%o.Q
        for i,n in enumerate(range(a,o.end)):
            Z[i+1]=16*Z[i]+o.Q*o.complement_force(n)
        H=history(o,2,scaled=Z)
        self.assertEqual(H.force_mismatches,0)
        self.assertIn(a,H.contact_starts)
        self.assertTrue(H.bound.certified)
        self.assertTrue(all(b-c>H.bound.repulsion for c,b in zip(H.contact_starts,H.contact_starts[1:])))

    def test_full_grid_actual_positive_seam(self):
        o=self.o;tape,n=seam_control(o)
        H=history(o,3,scaled=tape)
        self.assertEqual(H.force_mismatches,0)
        self.assertIn(n,H.seam_starts)
        self.assertIn(n,H.contact_starts)
        self.assertEqual(sum(row[n-o.start] for row in H.seams),1)
        self.assertNotEqual(tape,source_states(o))
        self.assertNotEqual(H.words[-1],readout_words(H))

    def test_rank_coherence_exact_and_reject_nonrefinement(self):
        o=self.o;H=history(o,2);w=tuple(range(1,len(o.ports)+1))
        for a,b in zip(H.words,H.words[1:]):
            S=rank_split(o,a,b,w)
            self.assertEqual(S.parent_rank-S.child_rank,S.cross_rank-S.compression)
            self.assertEqual(S.parent_time-S.child_time,S.cross_time)
        S=rank_split(o,H.words[1],H.words[1],w)
        self.assertEqual((S.cross_rank,S.compression,S.cross_time),(0,0,0))
        with self.assertRaises(ValueError):rank_split(o,H.words[1],H.words[0],w)

if __name__=="__main__":unittest.main()
