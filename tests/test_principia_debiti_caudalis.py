import unittest
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import random,sys

p=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_debiti_caudalis/tail_debt.py"
s=spec_from_file_location("native_tail_debt",p)
t=module_from_spec(s);sys.modules[s.name]=t;s.loader.exec_module(t)


def literal(h,n):
    """Independent exact odd map; no canonical-head or Newton step."""
    x=h;blocks=[];labels=[];states=[];ends=[]
    for _ in range(n):
        ell=0
        while True:
            states.append(x)
            y=3*x+1;k=0
            while y%2==0:y//=2;k+=1
            labels.append(k);x=y;ell+=1
            if k>1:break
        blocks.append((ell,k-1));ends.append(x)
    return dict(end=x,blocks=blocks,labels=labels,states=states,ends=ends)


class TailDebtTests(unittest.TestCase):
    def test_two_clocks_against_literal(self):
        for h in range(1,1200,2):
            if (h+1)%3==0:continue
            z=t.actual_history(h,12)
            ref=literal(h,12)
            self.assertEqual([(e["ell"],e["r"]) for e in z["rows"]],ref["blocks"])
            self.assertEqual([e["end"] for e in z["rows"]],ref["ends"])
            self.assertEqual(z["J"],len(ref["labels"]))
            self.assertEqual(z["end"],ref["end"])
            for cut in (1,2,4,8):
                w=t.witness(z,cut)
                count=sum(all(k==1 for k in ref["labels"][i:i+cut])
                          for i in range(0,len(ref["labels"])-cut+1))
                self.assertEqual(count,w["tail"])
                if w["endpoint_non_descent"]:
                    self.assertGreaterEqual(w["tail"],w["required_tail"])
                if w["exact_descent_certificate"]:
                    self.assertLess(z["end"],h)
            direct=F(1)
            for x in ref["states"]:direct*=1+F(1,3*x)
            self.assertEqual(z["ordinary_product"],direct)

    def test_endpoint_not_borrowed(self):
        # This source ends a discharge with different next-a from executed a.
        found=False
        for h in (3,7,27,45,16*3**7-3):
            for n in (1,2,5):
                z=t.actual_history(h,n)
                f=z["rows"][-1]
                self.assertEqual(z["J"],z["A_out"]+t.R.rail(h)["L"]-f["next_a"])
                self.assertEqual(f["S"],z["J"]-f["next_c"])
                found |= z["J"]!=z["A_out"]
        self.assertTrue(found)

    def test_gamma_talisman_original_source(self):
        for h in (1,27,45,16*3**5-3,4*(6*8**8-1)-1):
            z=t.actual_history(h,8,verify=True)
            self.assertEqual(z["end"],literal(h,8)["end"])
        # Mutate the actual-path word: an altered final excess contradicts replay.
        h=27;z=t.actual_history(h,4)
        e=z["rows"][-1];word=tuple(k for a in z["rows"] for k in (1,)*(a["ell"]-1)+(a["r"]+1,))
        with self.assertRaises((ValueError,AssertionError)):
            t.R.verify_paths(h,word[:-1]+(word[-1]+1,),e["next_head"],(1,)*e["next_c"])

    def test_newton_local_residue_without_endpoint(self):
        for h in (1,3,27,45,97,4*(6*8**12-1)-1):
            ref=literal(h,12)
            for b in range(1,11):
                counts=Counter();unknown=0
                for i,x in enumerate(ref["states"]):
                    z=t.local_residue(ref["labels"][i:i+b-1],b)
                    if z is None:unknown+=1
                    else:
                        self.assertEqual(z,x%2**b)
                        counts[z]+=1
                got=t.residue_census(ref["blocks"],b)
                self.assertEqual(got["counts"],dict(counts))
                self.assertEqual(got["unknown"],unknown)
                # Source-local all-ones congruence, even terminal boundary.
                self.assertEqual(got["minus_one"],sum(x%2**b==2**b-1 for x in ref["states"]))
        self.assertIsNone(t.local_residue([1,1],5))
        self.assertEqual(t.local_residue([1,1],3),7)

    def test_joint_deep_occupancy_and_phase_receipt(self):
        for h in (1,27,45,16*3**7-3,4*(6*8**16-1)-1,2**100-1):
            if (h+1)%3==0:continue
            z=t.actual_history(h,12)
            ref=literal(h,12)
            for b,c in ((1,0),(2,3),(5,1),(8,4),(20,12)):
                w=t.joint_deep_census(z,b,c)
                matches=[x for x in ref["states"] if (x+1)%2**b==0]
                self.assertEqual(w["binary"],len(matches))
                self.assertEqual(w["joint"],sum((x+1)%3**c==0 for x in matches))
                self.assertLessEqual(F(w["lost"],w["J"]),w["loss_bound"])
                self.assertLessEqual(b*w["segments"],w["J"])
            self.assertEqual(z["ordinary_product"],
                F(z["end"],h)*F(2)**z["R"]*F(2,3)**z["J"])

    def test_return_bound_and_long_expanding_control(self):
        for n in (8,64,140,200):
            h=4*(6*8**n-1)-1
            z=t.actual_history(h,n);w=t.witness(z)
            self.assertTrue(z["distinct_arrivals"])
            self.assertGreaterEqual(z["end"],h)
            self.assertEqual((z["J"],z["R"]), (2*n,n))
            self.assertLessEqual(z["carry_product"]**2,z["square_bound"])
            self.assertEqual(w["tv_expansion"],F(3,4))
            self.assertFalse(w["joint_camouflage_gate"])
            if n>=140:self.assertLessEqual(F(z["carry_ceiling"],n),F(1,20))
        for n in range(140,1500):
            self.assertGreaterEqual(F(3,2)**(2*(n//20)),n+1)
        # Root repeats, so distinct-arrival bound is unavailable.
        z=t.actual_history(1,140)
        self.assertIsNone(z["square_bound"])
        self.assertFalse(t.witness(z)["exact_descent_certificate"])

    def test_joint_gate_constructed_reference_holds(self):
        passes=0
        for seed in (77131,77132,77133,77134):
            h,f=t.reference_lift(2,5,180,random.Random(seed))
            z=t.actual_history(h,180);w=t.witness(z)
            self.assertEqual(z["rows"][-1]["carry"],f["C"])
            self.assertEqual(z["end"],literal(h,180)["end"])
            if w["joint_camouflage_gate"]:
                passes+=1
                self.assertTrue(w["exact_descent_certificate"])
                self.assertLess(z["end"],h)
        self.assertGreater(passes,0)

    def test_sparse_tail_symbolic_control_and_boundary(self):
        # Synthetic word, not claimed as a trajectory. One added long block
        # section dominates actual clock even though the block count barely changes.
        base=[(1+(i&-i).bit_length()-1,1) for i in range(1,257)]
        changed=list(base)
        changed[63]=(base[63][0]+10**6,1)
        for b in (2,4,8):
            a=t.residue_census(base,b);z=t.residue_census(changed,b)
            self.assertEqual(z["J"]-a["J"],10**6)
            self.assertEqual(z["minus_one"]-a["minus_one"],10**6)
            self.assertGreater(F(z["minus_one"],z["J"]),F(99,100))
        # A finite suffix unavailable is never replaced by a fabricated read.
        self.assertEqual(t.residue_census([(1,1)],10)["unknown"],1)

    def test_exact_constants(self):
        self.assertLess(3**17,2**27)
        self.assertGreater(F(17,10)*F(63,40),F(174,67)+F(1,20))
        self.assertEqual(t.clipped_tv([1,1,1,1,2,2,3,4],4),0)
        with self.assertRaises(ValueError):t.witness(t.actual_history(27,3),4,2,1)


if __name__=="__main__":unittest.main()
