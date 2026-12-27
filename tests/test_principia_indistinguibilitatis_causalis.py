import unittest
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import sys

p=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_indistinguibilitatis_causalis/observer.py"
s=spec_from_file_location("causal_indist",p)
o=module_from_spec(s);sys.modules[s.name]=o;s.loader.exec_module(o)


def step(x):
    v=3*x+1;a=0
    while v%2==0:v//=2;a+=1
    return v,a


def literal_macro(h):
    x=h;L=0
    while True:
        x,A=step(x);L+=1
        if A>1:break
    y=x;c=0
    while (x+1)%3==0:x=(2*x-1)//3;c+=1
    a=0;v=y+1
    while v%2==0:v//=2;a+=1
    return x,(A-1,a,c,(v//3**c)%6),L


def literal_words(L,sigma,qs,depth):
    cnt=[Counter() for _ in range(depth+1)]
    for q in qs:
        x=(sigma+6*q)*2**L-1;w=()
        cnt[0][w]+=1
        for i in range(1,depth+1):
            x,m,_=literal_macro(x);w+=(o.D.Mark(*m),);cnt[i][w]+=1
    return cnt


class IndistinguishabilityTests(unittest.TestCase):
    def test_crt_joint_and_mutated_port(self):
        for h in (1,3,7,27,45,81,16*3**5-3):
            if o.R.rail(h)["c"]:continue
            for f in o.native_history(h,5):
                v,m=o.native_cell(f)
                for b,c in ((0,0),(1,0),(4,0),(0,3),(3,2)):
                    d=o.source_modulus(b,c);g=gcd(m,d)
                    samples=Counter((v+m*j)%d for j in range(d//g))
                    law=[F(samples[z],d//g) for z in range(d)]
                    self.assertEqual(law,[o.conditional_residue(f,z,b,c) for z in range(d)])
                    self.assertEqual(sum(law),1)
                    self.assertEqual(sum(abs(p-F(1,d)) for p in law)/2,o.conditional_tv(f,b,c))
                    if g>1:
                        self.assertTrue(o.compatible(f,v%d,b,c))
                        self.assertFalse(o.compatible(f,(v+1)%d,b,c))

    def test_rank_law_with_complete_context(self):
        for h in (1,3,27,45,16*3**4-3):
            for f in o.native_history(h,3):
                counts=Counter()
                for q in range(2**8):
                    x=(f["unit_offset"]+f["unit_slope"]*q)*2**f["L"]-1
                    _,mark,_=literal_macro(x)
                    counts[mark[:2]]+=1
                for r in range(1,5):
                    for a in range(1,5):
                        self.assertEqual(F(counts[r,a],2**8),o.next_pair_mass(f,r,a))
                        self.assertEqual(o.next_pair_mass(f,r,a),F(1,2**(r+a)))

    def test_record_shell_reference_and_mutation(self):
        f=o.D.cylinder(1,5,())
        row=o.N.refine(f,2,1)
        self.assertTrue(row["record"])
        for g in range(8):
            for sigma in (1,5):
                z=o.N.lift_record(f,row,g,sigma)["child"]
                self.assertEqual(F(f["M"],z["M"]),F(1,2**3*3**(g+1)))
                v,m=o.native_cell(z)
                self.assertEqual(o.cell_likelihood(z,v),m)
                self.assertEqual(o.cell_likelihood(z,(v+1)%m),0)
        # Conditioned on binary pair: sum over both signs and g < G.
        G=8
        self.assertEqual(sum(F(2,3**(g+1)) for g in range(G)),1-F(1,3**G))

    def test_full_cohort_against_independent_literal_and_crt(self):
        for L,sigma,qs in ((1,1,range(128)),(3,5,range(253,381)),(8,1,range(11,142,3))):
            rows=o.finite_law(L,sigma,qs,6)
            cnt=literal_words(L,sigma,qs,6)
            for row,c in zip(rows,cnt):
                # Independent parent affine/CRT solver applied to independent literal labels.
                pairs=[(n,o.D.cylinder(L,sigma,w)) for w,n in c.items()]
                mass=sum(F(6,d["M"]) for _,d in pairs)
                tv=1-sum(min(F(n,len(qs)),F(6,d["M"])) for n,d in pairs)
                self.assertEqual((row["words"],row["support_mass"],row["tv"]),(len(c),mass,tv))

    def test_binary_cofinal_ternary_stabilization_and_root(self):
        for h in (1,3,27,45,4*(6*8**16-1)-1):
            fs=o.native_history(h,16)
            v0=o.R.rail(h);q=(v0["u"]-fs[0]["initial"])//6
            for i,f in enumerate(fs):
                self.assertEqual(o.conditional_tv(f,2*i,0),1-F(1,4**i))
                v,m=o.native_cell(f)
                if m>q:self.assertEqual(v,q)
                self.assertEqual(o.conditional_tv(f,0,8),1-F(1,3**min(8,f["H"]-1)))
            self.assertLessEqual(fs[-1]["H"],max(1,o.N.clock_horizon(h)-1))
        root=o.finite_law(1,1,[0],8)
        self.assertEqual([z["tv"] for z in root],[1-F(1,4**i) for i in range(9)])
        # Long no-descent control: no extra ternary input even as binary observer separates.
        fs=o.native_history(4*(6*8**16-1)-1,16)
        self.assertTrue(all(f["H"]==1 and o.conditional_tv(f,0,8)==0 for f in fs))

    def test_gamma_talisman_carry_and_hostile_mutation(self):
        for h in (1,27,45,16*3**4-3):
            f=o.native_history(h,4,verify=True)[-1]
            t=o.D.gamma_marks(f)
            self.assertEqual(t["filtered"][-1],f["C"])
            for row,ports in zip(f["rows"],t["ports"]):
                self.assertTrue(all(row[k]==p["decoded"] for k,p in ports.items()))
            bad=dict(f,rows=[dict(row) for row in f["rows"]])
            bad["rows"][-1]["C"]+=1
            with self.assertRaises(AssertionError):o.D.gamma_marks(bad)

    def test_exact_tail_witness_and_controls(self):
        for h in range(3,771,2):
            if (h+1)%3==0:continue
            for depth in (1,3,9):
                z=o.tail_witness(h,depth,2)
                if z["endpoint_non_descent"]:
                    self.assertGreaterEqual(z["tail"],z["required_tail"])
        for depth in (8,24,64):
            z=o.tail_witness(4*(6*8**depth-1)-1,depth,1)
            self.assertTrue(z["endpoint_non_descent"])
            self.assertEqual((z["A"],z["R"],z["tail"]),(2*depth,depth,depth))
            self.assertGreaterEqual(z["tail"],z["required_tail"])
        with self.assertRaises(ValueError):o.tail_witness(27,4,2,2,1)

    def test_actual_odd_phase_carry_identity(self):
        for h in (1,27,97,4*(6*8**20-1)-1):
            x=h
            for _ in range(32):
                y,a=step(x)
                self.assertEqual(F(y*2**a,3*x),1+F(1,3*x))
                x=y
        self.assertEqual(step(1),(1,2))
        # Root locks the phase by exactly compensating 3/2**2.
        self.assertEqual(F(3,4)*(1+F(1,3)),1)


if __name__=="__main__":unittest.main()
