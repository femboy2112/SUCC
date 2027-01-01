from fractions import Fraction as F
from random import Random
import unittest

from observational_succ.talisman_recursive import (
    BBP,atoms,transformed,signature,coboundary,shift_eval,shift_product,
    pascal,block_filter,gamma_quotient,harmonic_seam,rational_null_control,
    null_control_tape,polynomial_force,native_filter,phase_split,clock_period,
    collision_bound,dual_certificate,frequency_transport_budget,aligned_weights,
    phase_table,phase_energy,reduce_monomials,filtered_polynomial,tail_poles,
)
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_realization import (
    mixed_tail,completion_seam_control,realize,newton_tail,beta_unit,determinant,
)
from observational_succ.talisman_memory import mixed_difference,completed_words
from observational_succ.talisman_pascal_growth import native_pair


class RecursiveTests(unittest.TestCase):
    def test_four_signature_and_filter(self):
        A=atoms(BBP);S=signature(A)
        self.assertEqual(S,{(F(1,8),0,1):F(1,2),(F(1,2),0,1):F(-1,4),
                            (F(5,8),0,1):F(-1,8),(F(3,4),0,1):F(-1,8)})
        for hs in ((1,),(1,1,1),(2,5,8),(1,3,13,17)):
            p,c=pascal(hs);self.assertEqual(len(c),2**len(hs))
            f=shift_eval(p)
            self.assertEqual(signature(transformed(A,p)),{k:f*v for k,v in S.items()})
            self.assertEqual(shift_eval(p,1),0)
            with self.assertRaises(ValueError):coboundary(transformed(A,p))

    def test_constructive_quotient_arbitrary_poles(self):
        rng=Random(8182)
        for h in (1,2,5):
            G={(F(a,5),j,m):F(rng.randrange(-9,10),7) for a in (1,3) for j in range(-4,6) for m in (1,3)}
            G={k:v for k,v in G.items() if v}
            B=transformed(G,{0:16**h,h:-1})
            self.assertFalse(signature(B,h));self.assertEqual(coboundary(B,h),G)
            B[(F(2,5),-1,2)]=F(5,9)
            with self.assertRaises(ValueError):coboundary(B,h)

    def test_all_block_classes(self):
        A=atoms(BBP)
        for h in (1,2,3,7,11):
            C=transformed(A,block_filter(h));S=signature(C,h)
            self.assertEqual(len(S),4*h)
            self.assertEqual(S,{(a,j,m):v*16**(h-1-j) for (a,_,m),v in A.items() for j in range(h)})
            with self.assertRaises(ValueError):coboundary(C,h)
            self.assertFalse(signature(transformed(C,{0:16**h,h:-1}),h))

    def test_polynomial_division(self):
        for poly in ({0:1},{0:16,1:-1},{0:5,1:-7,19:11},pascal((3,7,8))[0]):
            q=gamma_quotient(poly)
            self.assertEqual(shift_eval(shift_product(q,{0:-16,1:1}),3),
                             shift_eval(poly,3)-shift_eval(poly))

    def test_positional_quotient_and_meromorphic_tail(self):
        p,c=pascal((1,3,5));poly=filtered_polynomial(BBP,p)
        self.assertEqual(reduce_monomials(poly),tuple(shift_eval(p)*v for v in reduce_monomials(BBP)))
        A=atoms(poly);S=signature(A)
        for J in (9,17,33):
            self.assertEqual(tail_poles(A,J),{(a,J,m):v*F(16)**(-J-1) for (a,j,m),v in S.items()})
        self.assertEqual(reduce_monomials(filtered_polynomial(BBP,{0:16,1:-1})),(0,)*8)
        self.assertEqual(harmonic_seam(5,poly)[2],0)

    def test_harmonic_seam_and_unbalanced_control(self):
        for N in (1,4,19,101):
            H,rows,common,total,bound=harmonic_seam(N)
            self.assertEqual(common,0)
            self.assertEqual(total,sum(polynomial_force(BBP,n) for n in range(N)))
            self.assertEqual(total,sum(r[5] for r in rows))
            _,R,cm,_,_=harmonic_seam(N,(4,))
            self.assertEqual(cm,H/2)
            later=harmonic_seam(N+17)[3]
            self.assertTrue(0<later-total<=bound)

    def test_positive_nontelescoping_rational_control(self):
        P,N,R,V,bounds=rational_null_control()
        self.assertEqual(bounds,(F(37,8),F(87,8)))
        S=signature(atoms(P));self.assertEqual(len(S),7)
        for h in (1,2,7):
            self.assertEqual(len(signature(transformed(atoms(P),block_filter(h)),h)),7*h)
        for k in (1,3,6):
            self.assertTrue(signature(transformed(atoms(P),pascal((1,)*k)[0])))
        tape=null_control_tape(25)
        for n,U,t,Y,r in tape:
            self.assertEqual(Y,U+t)
            if n:self.assertEqual(Y.denominator,1)
            self.assertTrue(0<t<=beta_unit(n,1))
        m=tuple(tuple(polynomial_force(P,i+j+1) for j in range(6)) for i in range(6))
        self.assertGreater(determinant(m),0)

    def test_native_gamma_pascal_and_tail(self):
        o=Overlap.replay(certified_bank(1024));a=source_states(o)
        for tape in (a,literal_force_lock(o,256,128).scaled,completion_seam_control(o,2)):
            for hs in ((1,),(3,7),(1,1,5)):
                poly,_=pascal(hs)
                n=o.start+2;R=native_filter(o,n,poly,scaled=tape)
                self.assertEqual(R.exact,R.multiplier*R.origin_state+R.force)
                if tape==a:
                    direct,pred=mixed_difference(o,n,hs)
                    self.assertEqual(R.exact,(-1)**len(hs)*direct)
                    self.assertEqual(R.exact%o.Q,(-1)**len(hs)*pred%o.Q)
                if len(hs)==1:
                    pair=native_pair(o,n,hs[0],tape)
                    self.assertEqual(R.exact,-pair[4])
                lo,hi,*_=mixed_tail(n,hs,2)
                self.assertLessEqual(max(lo,R.tail_interval[0]),min(hi,R.tail_interval[1]))
                for k in (1,5,16):phase_split(o,R.exact,k)
        bad=list(a);bad[2]+=o.Q
        with self.assertRaises(ValueError):native_filter(o,o.start,pascal((1,1,1))[0],scaled=bad)

    def test_native_dual_energy_and_return(self):
        o=Overlap.replay(certified_bank(1024));p=o.ports[0]
        for hs in ((1,2),(p.order,)):
            poly,_=pascal(hs)
            D=dual_certificate(o,poly,limit=31,k=7)
            active,period=clock_period(o,D["multiplier"])
            self.assertEqual(p in active,hs!=(p.order,))
            self.assertEqual(D["bound"],collision_bound(D["N"],period))
            self.assertEqual(D["bound"],F(1,D["N"]))
        # All primary characters vanish under a multiplier divisible by Q.
        D=dual_certificate(o,{0:o.Q},limit=9,k=3)
        self.assertEqual(D["period"],1);self.assertEqual(D["bound"],1)
        labels=(3,5,7,11);w=aligned_weights(labels,23,9)
        self.assertTrue(all((v+9*b)%23==0 for v,b in zip(w,labels)))

    def test_quantized_exact_fourier_controls(self):
        lo,hi,eps,rows=phase_energy((0,1,2,3),4,4,512)
        self.assertTrue(lo<=1<=hi)
        lo,hi,_,_=phase_energy((0,0,0,0),4,4,512)
        self.assertTrue(lo<=4<=hi and lo>3)
        lo,hi,_,_=phase_energy((0,2,0,2),4,4,512)
        self.assertTrue(lo<=2<=hi)
        self.assertLess(eps,F(1,50))

    def test_recursion_twist_boundary_and_carried_completion(self):
        o=Overlap.replay(certified_bank(1024));actual=source_states(o)
        tape=completion_seam_control(o,2)
        R=realize(o,2,scaled=tape);mt=completed_words(o,2,scaled=tape)
        self.assertEqual(R.completed.integer,mt.integer);self.assertEqual(R.completed.carry[0],1)
        self.assertEqual(frequency_transport_budget(100,500,1,1),
                         min(F(2),F(2,500)+128*newton_tail(100,0).high))
        # An actual selected phase is bounded directly, not by dual average.
        lo,hi,_,_=phase_energy(actual,o.D,4,1024)
        self.assertTrue(0<=lo<=hi<=4)


if __name__=="__main__":unittest.main()
