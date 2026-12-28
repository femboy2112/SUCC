from fractions import Fraction as F
import unittest

from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import history,readout_words,seam_control
from observational_succ.talisman_memory import completed_words,seam_threshold,entropy,debruijn16
from observational_succ.talisman_innovation import BASE,prime_ward,ladder
from observational_succ.talisman_geodesic import (
    BANDS,CAP,U,band,project_sym,norm2,dot,band_bias,align,lifetime,
    signed_lifetime,lifetime_discrepancy,frame,bank_bands,overlap_ward,
)


class GeodesicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o=Overlap.replay(certified_bank(1024))

    def test_symmetry_bands_exact_and_translation(self):
        for e in range(16):
            v=tuple(F(int(k==e)) for k in range(16))
            bs=tuple(band(v,m) for m in BANDS)
            self.assertEqual(tuple(norm2(z) for z in bs),CAP)
            self.assertEqual(tuple(sum(z[k] for z in bs) for k in range(16)),tuple(x-y for x,y in zip(v,U)))
            for i,z in enumerate(bs):
                for w in bs[:i]:self.assertEqual(dot(z,w),0)
            for m,z in zip(BANDS,bs):
                shifted=v[-3:]+v[:-3];self.assertEqual(band(shifted,m),z[-3:]+z[:-3])
        # Half-alphabet uniform distribution has only parity band.
        ys=tuple(range(0,16,2))*2
        self.assertEqual(band_bias((0,)*len(ys),ys),(F(1,16),0,0,0))

    def test_true_stream_alignment_and_energy_geodesic(self):
        o=self.o;C=completed_words(o,3);A=align(C.completed,3)
        L=lifetime(A,check_vectors=True)
        self.assertEqual(L.geodesic_energy,BASE)
        self.assertEqual(tuple(sum(row[k] for row in L.atoms) for k in range(4)),CAP)
        self.assertEqual(sum(L.moment),sum(sum(row) for row in A.aligned)/3)
        self.assertLessEqual(lifetime_discrepancy(A.original,A.aligned),4*BASE*F(2,o.N))
        bad=list(C.completed);bad[1]^=16
        with self.assertRaises(ValueError):align(bad,3)

    def test_constant_field_retains_early_resonance_and_balanced_terminal(self):
        C=align((0,)*40,3);R=lifetime(C,check_vectors=True)
        self.assertEqual(R.atoms[0],CAP)
        self.assertEqual(R.atoms[-1],(0,0,0,0))
        self.assertEqual(sum(R.moment),BASE)
        # At depth 1 a balanced digit tape has only terminal mass.
        L=lifetime(align(tuple(range(16))*2,1),check_vectors=True)
        self.assertEqual(L.atoms[0],(0,0,0,0));self.assertEqual(L.atoms[-1],CAP)

    def test_debruijn_delayed_symmetry_break(self):
        k=2;d=5;cycle=debruijn16(k);N=len(cycle)+d-1
        words=tuple(sum(cycle[(i+j)%len(cycle)]*16**(d-1-j) for j in range(d)) for i in range(N))
        L=lifetime(align(words,d))
        self.assertEqual(L.atoms[k],CAP)
        self.assertTrue(all(a==(0,0,0,0) for j,a in enumerate(L.atoms) if j!=k))
        self.assertEqual(sum(L.moment),BASE*F(d-k,d))

    def test_carry_frames_exact_and_small_gain(self):
        o=self.o;d=2;tape,n=seam_control(o)
        for states in (source_states(o),tape,literal_force_lock(o,256,1024//8).scaled):
            H=history(o,d,scaled=states);C=completed_words(o,d,scaled=states)
            S=tuple(tuple(row[i] for row in H.seams) for i in range(o.N))
            R=tuple(seam_threshold(a,b,d,c) for a,b,c in zip(C.raw,C.completed,C.carry))
            for words,T in ((readout_words(H),S),(H.projection_words[-1],H.projection_thresholds),(C.completed,R)):
                P=frame(H.words[-1],words,T,d)
                self.assertLessEqual(float(P.discrepancy*d),4*entropy(T)+1e-10)
                self.assertEqual(sum(sum(x) for x in signed_lifetime(P.before)),BASE)
        with self.assertRaises(ValueError):frame((0,0),(0,1),(0,0),1)

    def test_overlap_transport_no_double_counting(self):
        labels=(0,0,1,0,1,1,1,0);ys=(0,1,2,3,4,5,6,7)
        W=overlap_ward(labels,ys,range(6),range(2,8))
        self.assertEqual(W.inclusion_exclusion,tuple(v-a-b for v,a,b in zip(W.merge_union,W.merge_left,W.merge_right)))
        R=overlap_ward(labels,ys,range(8),range(8))
        self.assertEqual(R.shared_drift,(0,0,0,0))
        self.assertEqual(R.inclusion_exclusion,(0,0,0,0))
        with self.assertRaises(ValueError):overlap_ward(labels,ys,range(4),range(4,8))

    def test_prime_band_factorization(self):
        o=self.o;H=history(o,2);weights=tuple(range(1,len(o.ports)+1))
        for w,e in ladder(H.words[-1],2):
            B=bank_bands(o,w,e,weights,direct=True);P=prime_ward(o,w,e,weights,direct=True)
            self.assertEqual(sum(B.positive),P.quadratic)
            self.assertEqual(sum(B.signed),P.signed_pair)
            self.assertEqual(sum(B.subtracted),P.primary_subtraction)
            self.assertEqual(sum(B.self_restored),P.self_restoration)

if __name__=="__main__":unittest.main()
