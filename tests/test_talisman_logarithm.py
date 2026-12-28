from fractions import Fraction as F
from itertools import product
from math import prod, gcd
from random import Random
import unittest

from observational_succ.talisman_overlap import Overlap, certified_bank
from observational_succ.talisman_history import history, seam_control
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_existential import current_energy
from observational_succ.talisman_logarithm import (
    unit,dirichlet_product,formal_log,formal_exp,euler_log,prime_powers,
    factor,gamma_coefficients,port_journal,native_stride,unit_pressure,
    chronological_form,compare_constants,log_matrix,solve_zero_mean,
    normalized_kernel,log_energy,log_ward,log_transport,radix_card,card_product,
    compression_certificate,causal_log_score,negative_log_deck,
)


class LogarithmTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o=Overlap.replay(certified_bank(1568))

    def test_negative_log_branches_preserve_winding(self):
        a=negative_log_deck((2,3,5,7),(0,0,0,0))
        b=negative_log_deck((2,3,5,7),(3,-1,0,0))
        self.assertEqual(a.signed_product,b.signed_product)
        self.assertEqual(a.signed_product,48)
        self.assertNotEqual(a.winding,b.winding)
        self.assertEqual(b.winding-a.winding,2)
        self.assertEqual(negative_log_deck((2,3,5),(0,-1,0)).signed_product,-8)

    def test_formal_euler_log_exp(self):
        for N in (1,2,3,16,37,64,95,128,199):
            J=(F(0),)+(F(1),)*N
            L=euler_log(N)
            self.assertEqual(formal_log(J),L)
            self.assertEqual(formal_exp(L),J)
            self.assertEqual(dirichlet_product(J,gamma_coefficients(N,-1)),unit(N))
            for alpha in (F(-2),-1,0,F(1,2),1,2,F(7,3)):
                G=gamma_coefficients(N,alpha)
                self.assertEqual(formal_exp(tuple(alpha*x for x in L)),G)
                for n in range(1,N+1):
                    fs=factor(n)
                    self.assertEqual(prod(p**v for p,v in fs),n)
                    for p,v in fs:
                        self.assertEqual(v*G[n],alpha*sum(G[n//p**k] for k in range(1,v+1)))
        L=euler_log(32)
        self.assertEqual((L[2],L[4],L[6],L[8],L[9],L[16]),(1,F(1,2),0,F(1,3),F(1,2),F(1,4)))

    def test_unit_action_and_unavailable_prime(self):
        for Q in (17,41,17*41):
            f={x:F((x*x+3*x)%19,19) for x in range(1,Q) if gcd(x,Q)==1}
            v,used,missing=unit_pressure(Q,f,61)
            self.assertGreater(v,0)
            self.assertTrue(all(gcd(a,Q)==1 for p,k,a,w in used))
            self.assertTrue(all(gcd(a,Q)>1 for p,k,a,w in missing))
            self.assertTrue(missing)
            self.assertEqual(unit_pressure(Q,{x:1 for x in f},61)[0],0)
        o=self.o;p=o.ports[0].p
        marked=port_journal(o,o.start,p,2)
        self.assertFalse(marked[0].available)
        self.assertEqual(marked[0].new_label,0)
        self.assertEqual(marked[0].multiplier*marked[0].old_label,
                         p*marked[0].overflow)
        self.assertTrue(all(x.available for x in marked[1:]))

    def test_native_stride_and_aliases(self):
        o=self.o;actual=source_states(o)
        for h in (1,2,3,7):
            marks,details,a=native_stride(o,o.start,h)
            self.assertEqual(a.residual,0)
            self.assertFalse(a.raw_current)
            self.assertEqual(tuple(r.weight for r in marks),(F(1,4*h*16**h),)*len(o.ports))
            self.assertEqual(a.end,a.predicted)
        bad=list(actual);bad[1]+=o.D
        m,d,a=native_stride(o,o.start,1,scaled=bad)
        self.assertEqual(a.residual,1)
        self.assertEqual(a.end%1,a.predicted%1)
        self.assertTrue(a.raw_current)
        lock=literal_force_lock(o,256,1568//8)
        self.assertEqual(native_stride(o,o.start,2,scaled=lock.scaled)[2].residual,0)

    def test_log_green_enclosures_and_contact_price(self):
        rng=Random(419208)
        for m,q,H in product((2,3,4,7,16),(F(1,16),F(1,256)),(3,8)):
            c,kappa,e=compare_constants(q,H)
            A=log_matrix(m,q,H)
            self.assertTrue(all(sum(row)==0 for row in A))
            K=normalized_kernel(m,q,H)
            self.assertEqual(sum(K),0)
            for _ in range(4):
                s=[F(rng.randrange(-7,8),5) for i in range(m-1)]
                s.append(-sum(s))
                base=current_energy(s)
                ell=log_energy(s,q,H)
                direct=solve_zero_mean(A,s)
                self.assertEqual(ell,c/(4*m)*sum(a*b for a,b in zip(s,direct)))
                self.assertLessEqual(base,ell)
                self.assertLessEqual(ell,(1+e)*kappa*base)
                z=sum(x*x for x in s)
                low=base+c*z/(m*(1+4*c));high=base+c*z/m
                self.assertGreaterEqual(ell,low)
                self.assertLessEqual(ell/(1+e),high)
            # Inverse upper enclosure shrinks under positive log truncation.
            s=(F(1),F(-1))+(F(0),)*(m-2)
            self.assertGreaterEqual(log_energy(s,q,H),log_energy(s,q,H+1))

    def test_chronological_boundary_not_wrapped(self):
        for N,H in ((1,3),(3,7),(17,8)):
            inside,tail=chronological_form((1,)*N,H=H)
            self.assertEqual(inside,0)
            self.assertGreater(tail,0)
            inside,tail=chronological_form(range(N),H=H)
            self.assertGreaterEqual(inside,0)
            self.assertGreaterEqual(tail,0)
        self.assertEqual(chronological_form((0,)*5),(0,0))

    def test_radix_corner_keeps_exit_rails(self):
        for a,b in product(range(1,40),repeat=2):
            c,k=card_product(radix_card(a),radix_card(b))
            self.assertEqual(c,radix_card(a*b))
            self.assertEqual(k,(radix_card(a)[1]+radix_card(b)[1])//4)
        total,inside,exit_price,ret,ext=compression_certificate((1,-2,3,4,-1),1024)
        self.assertEqual(total,inside+exit_price)
        self.assertEqual(tuple(r[2] for r in ret),(16,256))
        self.assertTrue(any(p==2 and k%4 for p,k,a,w,c in ext))
        self.assertTrue(any(p==3 for p,k,a,w,c in ext))
        self.assertGreater(exit_price,0)
        self.assertGreater(inside,0)

    def test_causal_log_ledger_and_future_guard(self):
        o=self.o
        for tape in (source_states(o),literal_force_lock(o,256,1568//8).scaled):
            done=completed_words(o,2,scaled=tape)
            for j in (0,1):
                sc=causal_log_score(done.completed,2,j)
                self.assertEqual(sc.pressure,sc.prequential_advantage+sc.regret)
                self.assertGreaterEqual(sc.regret,0)
        a=(0x12,0x23,0x31)
        b=(0x12,0x23,0x35)
        s=causal_log_score(a,2,1);t=causal_log_score(b,2,1)
        self.assertEqual(s.forecasts,t.forecasts)
        self.assertEqual(s.individual_losses[:-1],t.individual_losses[:-1])
        with self.assertRaises(ValueError):causal_log_score((0x12,0x34),2,1)

    def test_actual_conditionals_pressure_and_seam(self):
        o=self.o;actual=source_states(o)
        lock=literal_force_lock(o,256,1568//8)
        seam,n=seam_control(o)
        for tape in (actual,lock.scaled,seam):
            H=history(o,2,scaled=tape)
            V=tuple(o.ports[0].label(k) for k in range(o.start,o.end+1))
            for j in range(2):
                w=log_ward(H,j,V)
                self.assertEqual(w.pressure+w.accessible+w.complementary+w.primary,w.capacity)
                a,b,c,D=log_transport(o,H,j,scaled=tape)
                self.assertEqual(a,w.pressure)
                self.assertEqual(a,(1-F(j,o.N))*b+F(j,o.N)*c-D)
            self.assertGreaterEqual(sum(log_ward(H,j).pressure for j in range(2)),0)
        self.assertIn(n,history(o,2,scaled=seam).seam_starts)

if __name__=="__main__":unittest.main()
