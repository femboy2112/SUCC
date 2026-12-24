"""Regression controls for native cofinal coverage and full Green accounting."""
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as Q
from math import gcd
import unittest

P=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_vacui_cofinalis'
S=importlib.util.spec_from_file_location('vacuum_probe',P/'probe.py')
V=importlib.util.module_from_spec(S);S.loader.exec_module(V)

class CofinalVacuum(unittest.TestCase):
    def test_cofinal_bank(self):
        last=set();H=0;M=1
        for r in range(1,7):
            c=V.cofinal(r,H)
            bank=set(map(tuple,c['bank']))
            self.assertTrue(last<bank)
            self.assertEqual(c['M']%M,0)
            self.assertGreater(c['H'],H)
            self.assertEqual(c['D'],15**r)
            self.assertEqual(c['K'],r+1)
            self.assertGreaterEqual(c['L'],c['D'])
            self.assertTrue(all(a['s']>r for a in c['atoms']))
            last,H,M=bank,c['H'],c['M']

    def test_arithmetic_coverage(self):
        H=0
        for r in range(1,5):
            c=V.cofinal(r,H);H=c['H']
            for N in (H,H+1,H+c['M']*c['L']-1):
                cov=V.coverage(c,N)
                self.assertLessEqual(Q(cov['delta']),Q(1,r*r))
                self.assertEqual(cov['covered']+cov['uncovered'],N)
                self.assertEqual(cov['covered'],cov['cohorts']*c['L'])

    def test_small_partition_oracle(self):
        c=V.parameters([],[(3,2),(5,2)],2)
        b,M,L=(c[k] for k in ('b','M','L'))
        for tail in (0,1,M*L-1):
            N=b+2*M*L+tail
            ticks=[n0+t*M for n0 in V.starts(c,N) for t in range(L)]
            self.assertEqual(sorted(ticks),list(range(b,b+2*M*L)))

    def test_exact_cosets_all_residues_shifted(self):
        c=V.parameters([],[(3,3),(5,2)],3)
        b,M,L,D=(c[k] for k in ('b','M','L','D'))
        for n0 in range(b,b+M):
            for i,d in ((0,1),(1,2),(2,3),(7,6)):
                xs=[V.vacuum(c,n0+(t+i)*M) for t in range(L)]
                ys=[V.vacuum(c,n0+(t+i+d)*M) for t in range(L)]
                hist=V.Counter((y-x)%1 for x,y in zip(xs,ys))
                self.assertEqual(len(hist),D//gcd(D,d))
                self.assertEqual(len(set(hist.values())),1)

    def test_nonempty_old_bank(self):
        c=V.parameters([(3,1)],[(3,4),(5,3)],3)
        native=V.E.chart([(3,1)],[(3,4),(5,3)])
        self.assertEqual((c['M'],c['L'],c['D']),
                         (native['M'],native['L'],native['fold_modulus']))
        self.assertTrue(all(c['M']%(V.U.order16(p)*p**(2*s))==0
                            for p,s in c['bank']))

    def test_clock_mutation(self):
        with self.assertRaises(ValueError):V.parameters([(3,2)],[(3,2)],2)
        with self.assertRaises(ValueError):V.parameters([],[(3,2),(3,3)],2)
        with self.assertRaises(ValueError):V.coverage(V.cofinal(1),0)

    def test_haar_reference_and_cross_cancellation(self):
        c=V.oracle_controls()
        self.assertGreater(Q(c['coherent_transverse']),0)
        self.assertEqual(Q(c['aggregate_transverse']),0)
        self.assertEqual(Q(c['mean_transverse']),
             (1-Q(1,25))*Q(1,6)*(Q(1,3)+Q(2,3*257**2)))

    def test_report_refinement_budget(self):
        # Exact conditional Green calculation on four equally likely phases.
        y=[Q(i,4) for i in range(4)]
        energies=[V.B.green(y),V.B.mean([V.B.green(y[::2]),V.B.green(y[1::2])]),Q(1,6)]
        self.assertEqual(energies,[Q(1,96),Q(1,24),Q(1,6)])
        increments=[b-a for a,b in zip(energies,energies[1:])]
        self.assertEqual(sum(increments),Q(1,6)-energies[0])
        self.assertEqual(V.B.green([Q(0)]),energies[-1])
        self.assertEqual(V.B.green([x-Q(1,7) for x in y]),energies[0])

    def test_fixed_lag_forward_and_noninvariance_control(self):
        # Haar grid approximation: multiplication by odd c permutes a
        # coprime grid. Reflection fails without invariance: nonuniform
        # branch of a c-fold cover can project to a uniform discrete grid.
        grid=[Q(i,17) for i in range(17)]
        self.assertEqual(V.B.green([15*x for x in grid]),V.B.green(grid))
        branch=[x/15 for x in grid]
        self.assertEqual(V.B.green([15*x for x in branch]),V.B.green(grid))
        self.assertGreater(V.B.green(branch),V.B.green(grid))

    def test_pinned_finite_receipt(self):
        result=json.loads((P/'RESULTS.json').read_text())
        for c in result['native']:
            z=c['coverage'];self.assertEqual(z['covered'],len(c['cohorts'])*c['parameters']['L'])
            self.assertGreater(c['mean_transverse'][0],0)
            self.assertGreater(c['mean_transverse'][0],c['global_first_lag_transverse'][1])
            self.assertTrue(all(row['pairs'] for row in c['cohorts']))
            self.assertEqual(len({x[0] for x in c['raw_n_floor_error']}),len(c['raw_n_floor_error']))

    def test_independent_small_green_oracle(self):
        c=V.parameters([],[(3,2),(5,2)],3)
        b,M,L=(c[k] for k in ('b','M','L'))
        ys=[Q(V.E.floor_phase(b+i*M)[0],V.E.C.SCALE) for i in range(L+1)]
        z=[y-x for x,y in zip(ys,ys[1:])]
        self.assertEqual(V.B.direct_green(z),V.B.green(z))

if __name__=='__main__':unittest.main()
