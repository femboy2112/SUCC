from fractions import Fraction as F
from math import log
from collections import Counter
import unittest

from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import history,readout_words,seam_control
from observational_succ.talisman_memory import completed_words,seam_threshold,entropy
from observational_succ.talisman_innovation import (
    BASE,quadratic,refinement_gain,prime_ward,prequential,ladder,
    seam_transport,check_chronological_words,hot_word_lower,suffix_guard,
)


class InnovationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o=Overlap.replay(certified_bank(1024))

    def test_projection_reconstruction_and_degenerate_controls(self):
        ys=tuple(range(16))*2;empty=(0,)*len(ys)
        self.assertEqual(quadratic(empty,ys),0)
        G=refinement_gain(empty,ys,ys)
        self.assertEqual((G.gain,G.refined,G.residual),(BASE,BASE,0))
        self.assertEqual(quadratic(empty,(0,)*len(ys)),BASE)
        self.assertEqual(hot_word_lower((15,)*32,1),(F(1),BASE,BASE))
        a,b,c=hot_word_lower((65535,)*20+tuple(range(10)),4)
        self.assertGreater(b,0);self.assertGreaterEqual(c,b)
        with self.assertRaises(ValueError):refinement_gain(ys,empty,ys)

    def test_prequential_exact_regret_and_no_future_access(self):
        Y=(1,2,1,3,0,2,1);W=(0,0,1,0,1,1,0)
        P=prequential(W,Y)
        for i,(w,p) in enumerate(zip(W,P.forecasts)):
            past=[e for a,e in zip(W[:i],Y[:i]) if a==w]
            self.assertEqual(p,tuple(F(past.count(k),len(past)) if past else F(1,16) for k in range(16)))
        altered=prequential(W,Y[:-1]+(9,))
        self.assertEqual(P.forecasts,altered.forecasts)
        self.assertEqual(P.losses[:-1],altered.losses[:-1])
        self.assertEqual(P.cumulative_loss-P.hindsight_loss,P.exact_regret)
        self.assertEqual(P.empirical_bias-P.online_advantage,P.exact_regret/len(Y))
        B=prequential((0,)*32,(0,)*32)
        self.assertEqual(B.cumulative_loss,BASE)
        self.assertEqual(B.hindsight_loss,0)
        self.assertEqual(B.online_advantage,BASE-F(15,16*32))
        U=prequential((0,)*16,tuple(range(16)))
        self.assertEqual(U.empirical_bias,0)
        self.assertLess(U.online_advantage,0)

    def test_prime_form_factorization_and_signed_guard(self):
        o=self.o;H=history(o,2);w=tuple(range(1,len(o.ports)+1))
        for p,e in ladder(H.words[-1],2):
            Q=prime_ward(o,p,e,w,direct=True)
            self.assertEqual(Q.signed_pair,Q.direct_pair)
            self.assertEqual(Q.quadratic,Q.signed_pair+Q.primary_subtraction-Q.self_restoration)
        # Prime p=257, order 4; four alternating target labels.
        # A signed off-diagonal deletion graph is not a Gram projector.
        z=Overlap.replay((257,));self.assertEqual(z.ports[0].order,4)
        Q=prime_ward(z,(0,)*z.N,tuple(n%4 for n in range(z.start,z.end+1)),(1,),direct=True)
        self.assertGreater(Q.quadratic,0)
        self.assertLess(Q.signed_pair,0)

    def test_paid_seam_transports_including_positive_control(self):
        o=self.o;d=2;tape,n=seam_control(o)
        for states in (source_states(o),tape,literal_force_lock(o,16**d,1024//8).scaled):
            H=history(o,d,scaled=states)
            S=tuple(tuple(r[i] for r in H.seams) for i in range(o.N))
            T=seam_transport(H.words[-1],readout_words(H),S,d)
            self.assertLessEqual(float(sum(T.before_gain)),2*entropy(S)+1e-10)
            self.assertLessEqual(float(sum(T.after_gain)),2*entropy(S)+1e-10)
            P=seam_transport(H.words[-1],H.projection_words[-1],H.projection_thresholds,d)
            self.assertLessEqual(float(sum(P.before_gain)),2*entropy(H.projection_thresholds)+1e-10)
            C=completed_words(o,d,scaled=states)
            R=tuple(seam_threshold(a,b,d,c) for a,b,c in zip(C.raw,C.completed,C.carry))
            M=seam_transport(C.raw,C.completed,R,d)
            self.assertTrue(check_chronological_words(C.completed,d))
            self.assertLessEqual(float(sum(M.before_gain)),2*entropy(R)+1e-10)
        with self.assertRaises(ValueError):seam_transport((0,0),(0,1),(0,0),1)

    def test_reveal_order_on_actual_completed_stream(self):
        o=self.o;d=3
        C=completed_words(o,d)
        self.assertTrue(check_chronological_words(C.completed,d))
        bad=list(C.completed);bad[1]^=16
        self.assertFalse(check_chronological_words(bad,d))
        with self.assertRaises(ValueError):suffix_guard(bad,d)
        self.assertEqual(suffix_guard(C.completed,d),tuple(quadratic(w,e) for w,e in ladder(C.completed,d)))
        for w,e in ladder(C.completed,d):
            P=prequential(w,e)
            self.assertTrue(P.exact_regret>=0)
            self.assertLessEqual(P.empirical_bias,BASE)

if __name__=="__main__":unittest.main()
