"""RC algebra, native chronological gates, and hostile controls."""
import unittest
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from fractions import Fraction as F
from math import comb,prod
from itertools import product
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_resonantiae_continuationis/probe.py"
s=spec_from_file_location("rc_test",P);RC=module_from_spec(s);s.loader.exec_module(RC)

class ContinuationResonance(unittest.TestCase):
    def test_lane_product(self):
        for J,r,(l,c) in product((0,1,5,21,1000),range(6),RC.LANES):
            direct=sum(((-1)**i*comb(r,i)*F(c,8*(J+i)+l) for i in range(r+1)),F(0))
            self.assertEqual(RC.lane_difference(J,r,l,c),direct)

    def test_sum_matches_ancestor(self):
        for J,r in product((0,2,23,125,1048583),range(6)):
            self.assertEqual(RC.diff(J,r),RC.CC.moment(J,r))
            self.assertGreater(RC.diff(J,r),0)

    def test_moment_and_wrong_sign(self):
        self.assertEqual(sum(c for l,c in RC.LANES),0)
        self.assertEqual(sum(l*c for l,c in RC.LANES),-15)
        a=(3,-1,-1,-1)
        self.assertEqual(sum(a),0)
        self.assertNotEqual(sum(l*v for (l,c),v in zip(RC.LANES,a)),-15)

    def test_lane_tail_includes_sum(self):
        for k,j,r in product((1,2),(29,268,131073),range(1,5)):
            J=RC.CC.cut_at(k,j)
            vs=[RC.response_interval(k,j,J,r,lane=l) for l in RC.LANES]
            tot=RC.response_interval(k,j,J,r)
            self.assertTrue(RC.overlap(tot,tuple(sum(x[i] for x in vs) for i in (0,1))))

    def test_compensation_ancestor_enclosure(self):
        for k,j in product((1,3),(23,171,894,1048583)):
            J=RC.CC.cut_at(k,j)
            x=RC.response_interval(k,j,J,1)
            y=tuple(map(F,RC.CC.chronological_sample(k,j)["compensation_interval"]))
            self.assertTrue(RC.overlap(x,y))

    def test_gate_period_zero_dc(self):
        for M in (3,5,7,9,11,25,49,77,121):
            g=RC.gate_hist(M)
            self.assertEqual(g,[RC.gate(j,M) for j in range(M)])
            self.assertEqual(sum(g),0)
            for u in range(M):
                self.assertEqual(RC.gate(u+M,M),g[u])
            self.assertLessEqual(max(sum(g[:i]) for i in range(M+1))-min(sum(g[:i]) for i in range(M+1)),8)

    def test_lane_aliases(self):
        self.assertLess(len(set(r for r,c in RC.lane_sites(3))),4)
        self.assertLess(len(set(r for r,c in RC.lane_sites(5))),4)
        for M in (7,9,11,49,77):
            self.assertEqual(len(set(r for r,c in RC.lane_sites(M))),4)

    def test_single_primary_contact(self):
        for p,J in product((7,11,17,19,31),range(50)):
            hits=[(l,c) for l,c in RC.LANES if (8*J+l)%p==0]
            if not hits:continue
            self.assertEqual(len(hits),1)
            l,c=hits[0];n=8*J+l;a=RC.factor(n)[p]
            g=RC.diff(J,0)*p**a
            self.assertNotEqual(g.denominator%p,0)
            self.assertEqual(g.numerator*pow(g.denominator,-1,p)%p,c*pow(n//p**a,-1,p)%p)

    def test_two_oriented_force_contacts(self):
        for p,J in product((17,19,23,31),range(37)):
            hits=[(8*J+l+8*h,c*(-1)**h) for l,c in RC.LANES for h in (0,1) if (8*J+l+8*h)%p==0]
            if not hits:continue
            self.assertEqual(len(hits),1)
            n,c=hits[0];a=RC.factor(n)[p]
            g=RC.diff(J,1)*p**a
            self.assertNotEqual(g.denominator%p,0)
            self.assertEqual(g.numerator*pow(g.denominator,-1,p)%p,c*pow(n//p**a,-1,p)%p)

    def test_diagonal_phase_hist(self):
        for M in (7,9,25):
            for a,d in product(range(M),range(M)):
                self.assertEqual(RC.direct_diagonal_hist(M,a,d),RC.shift_hist(RC.phase_hist_gate(M,a),a*d))

    def test_pure_characters(self):
        for p,e in ((3,2),(7,1),(5,2)):
            M=p**e
            for a,s in product(range(M),range(M)):
                h=RC.reduced_pp(RC.pure_character_hist(M,a,s,3),p,e)
                self.assertEqual(bool(any(h)),(a+s)%M==0)

    def test_nonzero_matched_coefficients(self):
        for p,e in RC.PRIME_POWERS:
            for a in range(p**e):
                self.assertEqual(any(RC.reduced_pp(RC.phase_hist_gate(p**e,a),p,e)),a!=0)

    def test_residue_inversion(self):
        for p,e in ((3,1),(3,2),(5,2),(7,2),(11,1)):
            M=p**e
            hist=[RC.phase_hist_gate(M,a) for a in range(M)]
            self.assertEqual(RC.inverse_gate_hist(p,e,hist),RC.gate_hist(M))

    def test_composite_unreduced_inverse_is_wrong(self):
        # Orthogonality must occur at a primitive root, not in the raw Z[C_9].
        v=[0]*9
        for a in range(9):v[3*a%9]+=1
        self.assertGreater(len(set(v[1:])),1)
        self.assertEqual(RC.reduced_pp(v,3,2),(0,)*6)

    def test_missing_lag_mutation(self):
        M=17;a=3;d=2
        self.assertNotEqual(RC.reduced_pp(RC.phase_hist_gate(M,a,d),17,1),
                            RC.reduced_pp(RC.phase_hist_gate(M,a,0),17,1))

    def test_sign_mutation_and_abs_controls(self):
        M=17;x=RC.gate_hist(M)
        self.assertEqual(sum(x),0)
        self.assertGreater(sum(abs(v) for v in x),0)
        self.assertEqual(sum(x)+1,1)
        self.assertNotEqual(RC.reduced_pp(RC.phase_hist_gate(M,1),17,1),
                            RC.reduced_pp([-v for v in RC.phase_hist_gate(M,1)],17,1))

    def test_prime_log_exact_reconstruction(self):
        for J in (0,1,16,79,1001,1048583,1518488664):
            c=RC.log_carry(J,17)
            self.assertTrue(RC.overlap(c["odd"],RC.add(c["full"],RC.scale(RC.log_int(2),5))))
            self.assertTrue(RC.overlap(c["odd"],RC.add(RC.add(c["small"],c["large_prime"]),c["large_power"])))
            self.assertEqual([r["factorization"].get(2,0) for r in c["factors"]],[0,2,0,1])

    def test_log_odd_and_total_sign(self):
        for J in (16,1024,1048583):
            x=RC.log_carry(J)
            self.assertLess(x["full"][1],0)
            self.assertGreater(x["odd"][0],0)

    def test_log_bounds_consistency(self):
        a=RC.log_int(2);b=RC.log_int(3)
        self.assertTrue(RC.overlap(RC.log_int(6),RC.add(a,b)))
        self.assertTrue(RC.overlap(RC.log_int(81),RC.scale(RC.log_int(3),4)))

    def test_cutoff_runs_and_uniform_discrepancy(self):
        for k,X in ((1,91),(3,347)):
            rows=list(RC.cutoff_run(k,X,100))
            self.assertEqual([J for j,J in rows],[RC.CC.cut_at(k,j) for j,J in rows])
            blocks=1+sum((j-J)!=(j0-J0) for (j0,J0),(j,J) in zip(rows,rows[1:]))
            for M in RC.MODULI:
                acc=[0]
                for j,J in rows:acc.append(acc[-1]+RC.gate(J,M))
                self.assertLessEqual(max(acc)-min(acc),8*blocks)

    def test_shell_enclosures_and_phase_aligned_control(self):
        s=RC.shell(2,67)
        self.assertGreater(s["phase_aligned_control_abs_gate_7"],0)
        self.assertLessEqual(s["gate_partial_range"][7],8*s["blocks"])
        self.assertEqual(len(s["rows"]),67)
        for q,b in s["log_weighted_shell_enclosures"].items():
            self.assertTrue(RC.overlap(tuple(map(F,b["odd"])),RC.add(RC.add(tuple(map(F,b["small"])),tuple(map(F,b["large_prime"]))),tuple(map(F,b["large_power"])))))

    def test_raw_crt_and_kick_replay(self):
        h=RC.native_history(1,43,8)["rows"]
        for row in h:
            x=F(row["raw"])
            self.assertEqual(sum((F(a,P) for p,P,a in row["primary_coordinates"]),F(0))%1,x%1)
            if "kick" in row:
                self.assertEqual(sum((F(a,P) for p,P,a in row["force_primary_coordinates"]),F(0))%1,F(row["kick"])%1)
        for a,b in zip(h,h[1:]):
            self.assertEqual(F(b["raw"]),16*F(a["raw"])-F(a["kick"]))

    def test_primary_bank_mutation(self):
        x=F(7,3*5*16)
        self.assertEqual(sum((F(a,P) for p,P,a in RC.primary_coords(x,[2,3,5])),F(0))%1,x%1)
        with self.assertRaises(AssertionError):RC.primary_coords(x,[2,3])

    def test_raw_origin_lock_retains_force_gate(self):
        h=RC.native_history(2,41,8)["rows"]
        delta=F(1,1000000007)
        for i,(a,b) in enumerate(zip(h,h[1:])):
            x=F(a["raw"])+16**i*delta; nxt=F(b["raw"])+16**(i+1)*delta
            self.assertNotEqual(x,F(a["raw"]))
            self.assertEqual(16*x-nxt,F(a["kick"]))
            self.assertEqual(a["J"],RC.CC.cut_at(2,a["j"]))
            self.assertNotEqual(x%1,F(a["Gamma"]))

    def test_two_charge_families(self):
        a=[F(4),F(0),F(0),F(-1,2),F(-1,5),F(-1,6),F(0),F(0)]
        b=[F(0),F(-2),F(-2,3),F(-1,2),F(0),F(0),F(1,14),F(0)]
        for p in (17,29,19,31,41,43,53,71):
            self.assertEqual([RC.contact_weight(p,t) for t in range(1,9)],a if p%4==1 else b)
            for t in range(1,41):
                self.assertEqual(RC.contact_weight(p,t+8),RC.contact_weight(p,t)*F(t,16*(t+8)))

    def test_charge_sign_and_endpoint(self):
        for p in (17,19,29,31,103,127):
            for J in range(0,10*p):
                q,c=RC.rotating_charge(p,J)
                self.assertEqual(bool(q),bool(c))
                if c:self.assertEqual(q>0,p%4==1)
                if c and c[-1]["i"]==J:
                    w=F(c[-1]["weight"])
                    # Mutating current to old loses 1/16 of its marked weight.
                    self.assertNotEqual(q,q-w/16)

    def test_actual_primary_transport(self):
        n=RC.CC.AP.Native(2,99)
        for j in (40,65,99):
            J=n.cut[j]
            for p in (17,19,31,53,97,127,257):
                if p*p<=8*J+6 or n.m%p==0:continue
                q,_=RC.rotating_charge(p,J)
                beta=n.m*pow(16,j,p)*RC.mod_rat(q,p)%p
                self.assertEqual(RC.mod_rat(p*n.om[j],p),beta)
                self.assertEqual(n.om[j].denominator%p==0,beta!=0)

    def test_finite_height_qualified_nonvanishing(self):
        # Known prime greater than the finite 2^K*lcm height at K=2.
        for p in (1223,1231):
            self.assertEqual(RC.factor(p),{p:1})
            for t in (1,2):
                l=p*t%8
                if l not in dict(RC.LANES):continue
                J=(p*t-l)//8
                q,c=RC.rotating_charge(p,J)
                self.assertTrue(c)
                self.assertNotEqual(RC.mod_rat(q,p),0)

    def test_finite_height_counterexamples(self):
        for p,J,q0 in ((17,10,F(493,160)),(19,10,F(-95,32))):
            q,c=RC.rotating_charge(p,J)
            self.assertTrue(c)
            self.assertEqual(q,q0)
            self.assertEqual(RC.mod_rat(q,p),0)

if __name__=="__main__":unittest.main()
