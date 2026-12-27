import unittest
from fractions import Fraction as F
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from math import gcd,lcm
from itertools import product

p=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_ancorae_relativae/probe.py"
s=spec_from_file_location("ar",p);A=module_from_spec(s);s.loader.exec_module(A)
AP=A.AP;B=A.B

class RelationalAnchor(unittest.TestCase):
    def test_literal_g_and_positive_moments(self):
        for j in range(60):
            self.assertEqual(A.g(j+1),AP.force(j+1))
            self.assertGreater(A.E(j),0);self.assertGreater(A.H(j),0)
            self.assertLess(A.ratio(j),A.ratio(j+1))
            self.assertLess(A.pulse_ratio(j),A.pulse_ratio(j+1))
            self.assertLess(A.ratio(j),1)
            self.assertLess(A.pulse_ratio(j),F(1,B))
    def test_boundary_seam(self):
        self.assertEqual(A.potential(0),F(47,15))
        for j in range(20):
            self.assertEqual(A.potential(j+1)-A.potential(j),-A.E(j)/B**(j+1))
    def test_inverse_ratio_mutation(self):
        j=7
        self.assertEqual(A.invert_increasing(A.ratio,A.ratio(j),F(1)),j)
        for q in (F(1),F(0),(A.ratio(j)+A.ratio(j+1))/2):
            with self.assertRaises(ValueError):A.invert_increasing(A.ratio,q,F(1))
    def test_scale_labels(self):
        for k,j in product(range(1,6),(0,1,7,50)):
            m=B**k-1; self.assertEqual(A.label_from_scale(F(m*B**j)),(k,j,m))
        for v in (F(2),F(3,2),F(0),F(-15),F(4*15)):
            with self.assertRaises(ValueError):A.label_from_scale(v)
    def test_holonomy_orientation_direct(self):
        f=[F(2,3),F(5,7),F(-3,11),F(0)]
        self.assertEqual(A.rational_loops(f),[F(B-1,B*B)*(y-x) for x,y in zip(f,f[1:])])
    def test_holonomy_without_labels(self):
        n=AP.Native(4,130);j,t=112,14
        f=n.kicks[j:j+t];delta=A.rational_loops(f)
        out=A.decode_loops(delta)
        self.assertEqual((out["k"],out["j"],out["J"]),(4,j,n.cut[j]))
        self.assertEqual(out["ref"],n.om[j:j+t+1])
    def test_holonomy_after_plateau(self):
        n=AP.Native(2,142);j,t=130,12
        self.assertEqual(n.kicks[j],0)
        ref=A.decode_loops(A.rational_loops(n.kicks[j:j+t]))
        self.assertGreater(ref["run_index"],0)
        self.assertEqual(ref["ref"],n.om[j:j+t+1])
    def test_holonomy_mutation_and_sign(self):
        n=AP.Native(1,77);d=A.rational_loops(n.kicks[64:77])
        for bad in ([2*x for x in d],[-x for x in d],d[:2],d[:-1]+[d[-1]+1]):
            with self.assertRaises(ValueError):A.decode_loops(bad)
    def test_rational_loop_common_mode(self):
        n=AP.Native(1,77);f=n.kicks[64:77]
        self.assertEqual(A.rational_loops(f),A.rational_loops([x+F(1,7) for x in f]))
    def test_two_pulses_separated_by_plateau(self):
        n=AP.Native(2,135);j=129;f=n.kicks[j:135]
        self.assertTrue(f[0]);self.assertFalse(f[1]);self.assertTrue(f[2])
        self.assertEqual(A.decode_pulses(f)["ref"],n.om[j:136])
        self.assertEqual(A.decode_plateau(A.rational_loops(f))["ref"],n.om[j:136])
    def test_zero_or_single_unlabelled_force_refused(self):
        for word in ([0]*5,[0,1,0],[1,-1]):
            with self.assertRaises(ValueError):A.decode_pulses(word)
    def test_lane_ratio_one_impulse(self):
        n=AP.Native(3,190);j=171;r=5;J=n.cut[j+r]
        v=[(B-1)*n.m*F(B)**(j+r-J)*F(x) for x in n.edges[j+r]["signed_G_lanes"]]
        self.assertEqual(A.decode_lanes(v,r),(3,j,J))
        bad=v[:];bad[-1]*=2
        with self.assertRaises(ValueError):A.decode_lanes(bad,r)
        with self.assertRaises(ValueError):A.decode_lanes([-x for x in v],r)
    def test_coherent_frame_and_force_error(self):
        R=[F(8,7)]
        f=[F(3,5),F(1,2),F(0)]
        for v in f:R.append(B*R[-1]-v)
        h=F(7);c=F(3,11);x=[R[0]+h*c]
        err=[F(-1,13),F(4,17),F(0)]
        for a,e in zip(f,err):x.append(B*x[-1]-a-e)
        xi=A.transport_residual(x,R,h)
        self.assertEqual(xi[0],c)
        self.assertEqual([y-z for z,y in zip(xi,xi[1:])],[-e/(h*B**(r+1)) for r,e in enumerate(err)])
        for r in range(len(x)):
            s=F((-1)**r*(r+2),5);t=F(r,3)
            self.assertEqual((s*x[r]+t-(s*R[r]+t))/(s*h*B**r),xi[r])
    def test_order_boundary_calculation(self):
        # Independently calculate negative analytic order -1 and positive order 2.
        h=F(3,7);n=6;X=[h*B**i for i in range(n)]
        self.assertEqual([X[0]]+[X[i]-B*X[i-1] for i in range(1,n)],[h]+[0]*(n-1))
        self.assertEqual([sum((k+1)*B**k*X[r-k] for k in range(r+1)) for r in range(n)],
                         [h*B**r*(r+1)*(r+2)/2 for r in range(n)])
    def test_sieve_exhaustive(self):
        D=35;ref=F(2,7);f=[F(1,5),F(-2,7)]
        # independently enumerate actual raw trajectories of all seeds in floor aperture
        for seed in range(-30,31,3):
            x=[F(seed,D)]
            for a in f:x.append(B*x[-1]-a)
            floors=[(0,A.floor(x[0])),(1,A.floor(x[1]))]
            ms=[(0,6),(1,24),(2,5)]
            marks=[(r,m,int(D*x[r])%m) for r,m in ms]
            out=A.seed_fibre(D,ref,f,floors,marks)
            brute=[]
            for z in range(-100,101):
                y=[F(z,D)]
                for a in f:y.append(B*y[-1]-a)
                if all(A.floor(y[r])==w for r,w in floors) and all(int(D*y[r])%m==v for r,m,v in marks):
                    brute.append(z)
            self.assertEqual(out["count"],len(brute))
            self.assertEqual(out["first"],brute[0]);self.assertEqual(out["last"],brute[-1])
            self.assertEqual(out["modulus"],lcm(*(m//gcd(B**r,m) for r,m in ms)))
    def test_floor_ambiguity_and_empty(self):
        out=A.seed_fibre(7,F(0),[],[(0,0)],[])
        self.assertEqual((out["count"],out["first"],out["last"]),(7,0,6))
        out=A.seed_fibre(7,F(0),[],[(0,0),(0,1)],[])
        self.assertEqual(out["count"],0)
    def test_nondivisibility_and_crt_conflict(self):
        self.assertEqual(A.seed_fibre(1,F(0),[0],[],[(1,16,1)])["count"],0)
        self.assertEqual(A.seed_fibre(1,F(0),[],[],[(0,6,0),(0,4,1)])["count"],0)
    def test_unbounded_lattice(self):
        r=A.seed_fibre(1,F(0),[0,0],[],[(2,4096,256),(1,7,3)])
        self.assertIsNone(r["count"]);self.assertEqual(r["modulus"],16*7)
        self.assertEqual((B**2*r["residue"])%4096,256)
        self.assertEqual(B*r["residue"]%7,3)
    def test_erased_dyadic_bits(self):
        r=A.seed_fibre(17,F(0),[0,0],[(0,0)],[(2,B**2,0)])
        self.assertEqual((r["modulus"],r["count"]),(1,17))
    def test_cross_graph_one_constant_per_component(self):
        q=A.compare_graph([1,2,3,4],[(1,2,F(2)),(2,3,F(-1)),(1,3,F(1))],{1:F(8)})
        self.assertEqual(q[0]["offset"],8);self.assertIsNone(q[1]["offset"])
        self.assertEqual(q[0]["relative"][3],1)
        with self.assertRaises(ValueError):A.compare_graph([1,2,3],[(1,2,2),(2,3,-1),(1,3,2)],{})
        with self.assertRaises(ValueError):A.compare_graph([1,2],[(1,2,2)],{1:0,2:1})
    def test_cross_clock_flat_seams(self):
        n=[AP.Native(k,100) for k in (1,3)]
        data=[(z.cut[j],z.om[j]/(z.m*B**j)) for z,j in zip(n,(81,79))]
        J,R=data[0];K,S=data[1]
        lo,hi=sorted((J,K));seam=-sum((A.E(i)/B**(i+1) for i in range(lo,hi)),F(0))
        if K<J:seam=-seam
        self.assertEqual(S-R,seam)
    def test_wrong_seed_lock(self):
        r=A.lock_control(1,64,13,96)
        self.assertTrue(r["all_outside_grid"])
        self.assertEqual(r["floor_mismatches"],14)
        self.assertNotEqual(F(r["constant_relative_defect"]),0)
    def test_near_clone_same_floors(self):
        r=A.near_clone(1,64,13,96)
        self.assertNotEqual(r["true"],r["clone"])
        self.assertTrue(r["same_floors"]);self.assertTrue(r["same_modular_marks"])
    def test_native_full_certificate(self):
        r=A.native(2,122,17)
        self.assertEqual(r["J"],119)
        self.assertEqual(r["fresh_prime_packets"],14)
        self.assertEqual(r["late_floor_plus_mark"]["count"],1)
        self.assertEqual(r["mixed_seed_fibre"]["count"],1)
        self.assertLess(r["mixed_mark_width_hex"],r["physical_mark_width_hex"])
        self.assertFalse(r["Q_gt_twice_actual_height"])
        self.assertEqual(r["modular_label_sieve"]["labels"],
                         [{"k":2,"j":122,"J":119,"scale":r["scale"]}])
        self.assertEqual(len(r["modular_label_sieve"]["cut_candidates"]),1)
        self.assertGreater(int(r["modular_label_sieve"]["order_P"]),124)
    def test_modular_clock_corrupted_advance_and_chart(self):
        k,j,t=1,64,13;n=AP.Native(k,j+t)
        bp=A.GI.NV.AC.birth_partition(k,j,t);D=int(bp["D"])
        ps=[x["p"] for x in bp["profiles"]]
        q=int(A.GI.NV.HA.common_frame(k,j,t+1)["q"]);Q=q*int(bp["P"])
        z=[int(D*f) for f in n.kicks[j:j+t]]
        delta=[15*pow(16,-2,Q)*(y-x)%Q for x,y in zip(z,z[1:])]
        e=[x["e"] for x in n.edges[j:j+t]]
        good=A.modular_labels(Q,q,ps,D,delta,e)
        self.assertEqual(good["labels"][0]["J"],n.cut[j])
        word,_=A.GI.decode_force(Q,q,ps,delta)
        r=next(i for i,x in enumerate(word[ps[0]]) if x)
        bad=e[:];bad[r]=0
        with self.assertRaises(ValueError):A.modular_labels(Q,q,ps,D,delta,bad)
        with self.assertRaises(ValueError):A.modular_labels(Q,q,ps,D*ps[0],delta,e)

if __name__=="__main__":unittest.main()
