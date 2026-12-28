from fractions import Fraction as F
from random import Random
import unittest
from observational_succ.talisman_factorization import (
    factor_rail,formal_hyperbolic,lifted_norm,child_lag,factor_intertwiner,
    native_intertwiner,row_inner,rectangular_control,gauge_debt_bound,nonreturn_control,
)
from observational_succ.talisman_logarithm import factor
from observational_succ.talisman_pascal_growth import native_ladder,return_profile,native_pair
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_history import seam_control
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_existential import origin_ledger


class FactorizationTests(unittest.TestCase):
    def test_gamma_square_and_factor_fibers(self):
        from math import comb
        rail=factor_rail(128)
        for k in range(1,8):
            self.assertEqual(rail.square_root[2**k],F(comb(2*k,k),4**k))
        for n,row in enumerate(rail.fibers[1:],1):
            self.assertEqual(sum(r.forward for r in row),1)
            self.assertEqual(len(row),sum(n%a==0 for a in range(1,n+1)))
            self.assertFalse(any(r.minus for r in row))
        # Degenerate split carries no nontrivial two-factor support.
        edge=factor_rail(45,1)
        self.assertTrue(all(sum(r.forward!=0 for r in row)==1 for row in edge.fibers[1:]))

    def test_hyperbolic_signed_and_positive(self):
        for t in (F(0),F(1,6),F(-1,3),F(5,4),F(-3,2)):
            A,B,P,Q=formal_hyperbolic(63,t)
            self.assertEqual(tuple(x-y for x,y in zip(P,Q)),(F(0),)+(F(1),)*63)
        rail=factor_rail(91,F(2,3))
        A,B,P,Q=formal_hyperbolic(91,F(1,6))
        self.assertEqual((A,B),(rail.A,rail.B))
        self.assertTrue(any(x.minus for row in rail.fibers for x in row))

    def test_norm_difference(self):
        rng=Random(519)
        N=73;values=tuple(F(rng.randrange(-20,21),rng.randrange(1,8)) for _ in range(N))
        weights=tuple(F(rng.randrange(10),7) for _ in values)
        for a in (F(1,2),F(1,3),F(1)):
            ref,f,p,m,rows=lifted_norm(factor_rail(N,a),values,weights)
            self.assertEqual(ref,f)
            self.assertEqual(ref,p-m)
            self.assertEqual(len(rows),N)

    def test_gauge_stability(self):
        for alpha in (F(1,3),F(1,2),F(49,100),F(499,1000)):
            rho,bound,debt=gauge_debt_bound(factor_rail(131,alpha))
            self.assertTrue(all(x<=bound for x in debt))
            if alpha==F(1,2):self.assertEqual(bound,0)
        self.assertLess(gauge_debt_bound(factor_rail(131,F(499,1000)))[1],
                        gauge_debt_bound(factor_rail(131,F(49,100)))[1])

    def test_pair_phase_and_factor_transport(self):
        rng=Random(353)
        for N in (11,27,49):
            W=tuple(rng.randrange(4) for _ in range(N))
            Y=tuple(rng.randrange(16) for _ in W)
            T=child_lag(W,Y)
            excluded=tuple(range(1,min(5,N)))
            for alpha in (F(1,2),F(1,4),F(1)):
                r=factor_rail(N-1,alpha)
                for order in (3,8,15):
                    M=factor_intertwiner(T,r,order,excluded)
                    self.assertEqual(M.signed[0],sum(T.signed[h] for h in M.selected_lags))
                    self.assertEqual(M.signed[2]-M.signed[3],M.signed[0])
                    self.assertLessEqual(M.signed[0]**2,min(M.forward_bound_sq,M.symmetric_bound_sq))
                    for cell in M.cells:
                        self.assertEqual((cell.orientation+cell.dephase)%order,0)
                        self.assertEqual(cell.orientation,cell.u*cell.v%order)

    def test_full_fourier_nonunit_and_alignment(self):
        for r,k in ((7,1),(12,1),(12,4),(15,6),(8,0)):
            for u in range(r):
                for v in range(r):
                    x,c=row_inner(r,k,u,v)
                    self.assertEqual(x,r if k*(u-v)%r==0 else 0)
            average,aligned,hist,ali=rectangular_control(r,k)
            from math import gcd
            self.assertEqual(average,F(gcd(k,r),r))
            self.assertEqual(aligned,1)
            if r>1:
                u,v,f,_,_=nonreturn_control(r)
                self.assertEqual((u,v,f),(F(-1,r-1),1,F(1,r-1)))

    def test_native_wrong_entry_and_complete_phase(self):
        o=Overlap.replay(certified_bank(1024));d=2
        actual=source_states(o);lock=literal_force_lock(o,256,128);seam,_=seam_control(o)
        rail=factor_rail(o.N-1,F(1,3));port=max(o.ports,key=lambda p:p.order)
        for vals in (actual,lock.scaled,seam):
            H,done,T,raw,completed=native_ladder(o,d,vals)
            for j in (0,1):
                W=tuple(w//16**(d-j) for w in done.completed)
                E=tuple(w//16**(d-j-1)%16 for w in done.completed)
                t=child_lag(W,E)
                self.assertEqual(t.diagonal+sum(t.signed),completed[j].mass_excess)
                R,phase=native_intertwiner(o,t,rail,port,(1,2,3))
                self.assertEqual(R.signed[0],sum(t.signed[4:]))
                self.assertEqual(len(phase),o.N-1)
                self.assertEqual(R.signed[2]-R.signed[3],R.signed[0])
            # Full entry/current and paid Gamma pair remain independent.
            impulse=origin_ledger(o,vals)[1]
            self.assertEqual(bool(impulse[0]),vals!=actual)
            self.assertFalse(any(impulse[1:]))
            native_pair(o,o.start,3,vals)


if __name__=="__main__":unittest.main()
