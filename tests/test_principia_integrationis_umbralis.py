import unittest
from fractions import Fraction as Q
from pathlib import Path
import sys, importlib.util
PATH=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_integrationis_umbralis"
sys.path.insert(0,str(PATH))
import umbra as U
s=importlib.util.spec_from_file_location("integrationis_umbralis_probe",PATH/"probe.py")
P=importlib.util.module_from_spec(s);s.loader.exec_module(P)
class TestUmbra(unittest.TestCase):
    def test_euler_poisson_trace(self):
        for M in (2,3,5,8,16,17,31,64):
            a=U.euler_chart(M)
            self.assertEqual(a["trace"],Q(M*M-1,6*M*M))
    def test_shadow_charge(self):
        for a in U.modular_charge_chart():
            self.assertEqual(a["C"],256*(a["left"]+a["right"])/2)
    def test_parent_kernel_spline(self):
        for n in range(-101,102,3):
            for d in (1,7,16,17,32,65):
                x=Q(n,d)
                self.assertEqual(U.spline(x,16),U.V.C.kernel(x))
    def test_kinetic_discrete_newton(self):
        for x in ([1]+[0]*15,[Q(1,16)]*16,[Q(i,120) for i in range(16)],[Q(1,3),Q(2,3)]):
            a=U.kinetic_mass(x)
            self.assertEqual(a["energy"],Q(2,len(x))*U.dot(a["current"],a["current"]))
    def test_independent_shift_sweep(self):
        for M in (2,7,16,19):
            for z in ([Q(-1,2),Q(1,2),Q(2,3),Q(0),Q(5,6)], [Q(9,11)]*3,
                      [Q(1,17),Q(-3,31),Q(47,63),Q(77,16),Q(-9,17)]):
                a=U.shifted_histogram(z,M)
                self.assertEqual(a["pair_distribution"],U.pair_deposit(z,M))
    def test_fourier_exact_alias(self):
        for z in ([Q(1,3),Q(2,3),Q(0)], [Q(1,16)]*3,[Q(i,16) for i in range(16)],
                  [Q(1,37),Q(7,19),Q(-8,51),Q(31,16)]):
            a=U.shifted_histogram(z,16)
            self.assertEqual(U.alias_channels(a)["energy"],a["energy"])
    def test_refinement_commutation(self):
        for M in (2,7,16):
            for x in (Q(-2,7),Q(0),Q(1,16),Q(31,32),Q(81,19)):
                f=U.deposit(x,U.B*M)
                self.assertEqual(U.restrict(f,M),U.deposit(x,M))
                self.assertEqual(U.fold_push(f,M),U.deposit(U.B*x,M))
    def test_raw_current_crossing(self):
        for M in (2,7,16):
            for x,y in ((Q(-9,5),Q(17,3)),(Q(1,16),Q(0)),(Q(63,64),Q(65,64)),
                        (Q(0),Q(1)),(Q(1,7),Q(1,7))):
                a=U.current(x,y,M)
                self.assertEqual(sum(a["current"]),M*(y-x))
                self.assertEqual(U.norm1(a["current"]),M*abs(y-x))
        self.assertEqual(U.current(0,1,16)["divergence"],[0]*16)
        self.assertEqual(U.current(0,1,16)["current"],[1]*16)
    def test_native_collision_reference(self):
        for s,N,k in ((0,1,1),(0,9,1),(17,11,3),(63,8,2)):
            a=U.collision_bounds(s,N,k)
            self.assertEqual(a["reference"]["energy"],a["native_source"]["boundary_energy"])
            self.assertLessEqual(*a["combined_energy_range"])
    def test_diagonal_transport_holdout(self):
        for s,N,k,M in ((0,1,1,16),(0,2,1,16),(0,12,1,8),(21,8,3,16),(53,9,2,32)):
            a=U.compare_cut_transport(s,N,k,M)
            self.assertLessEqual(a["l1"],a["exact_cap"])
            if N>2:self.assertTrue(a["rows"])
    def test_nonlocked_stationary_obstruction(self):
        a=U.periodic_control()
        self.assertEqual(a["push"],a["coarse"]["pair_distribution"])
        self.assertEqual(a["coarse"]["collision"],7)
        self.assertGreater(a["coarse"]["energy"],0)
        self.assertEqual(len(set(a["phases"])),2)
    def test_locked_and_haar_grid_controls(self):
        a=U.shifted_histogram([Q(0)]*16,16)
        b=U.shifted_histogram([Q(i,16) for i in range(16)],16)
        self.assertEqual(a["energy"],U.green(16)[0])
        self.assertEqual(b["energy"],0)
        self.assertEqual(b["collision"],0)
    def test_chronological_refinement(self):
        for a in (Q(0),Q(1,17),Q(23,113),U.V.upper(31)):
            for r in (1,2,4):
                v=U.chronological_refinement(a,3,9,2,r)
                self.assertLessEqual(abs(v["direct"]-v["normalizer"]*v["base"]),v["boundary_cap"])
    def test_receipt_replay(self):
        import json,gzip
        self.assertEqual(P.run(),json.loads(gzip.decompress((PATH/"receipt.json.gz").read_bytes())))
if __name__=="__main__":unittest.main()
