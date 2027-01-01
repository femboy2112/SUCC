"""Exact finite controls; positive native orbit used only as validation."""
import itertools
import unittest
from fractions import Fraction as F
from observational_succ import talisman_mantissa_transport as t
from observational_succ.talisman_ternary_convergence import virtual_ledger

def oracle(x):
    word=[];y=x
    while True:
        z=3*y+1;a=0
        while z%2==0:z//=2;a+=1
        y=z;word.append(a)
        if a!=1:return y,tuple(word)

class MantissaTransport(unittest.TestCase):
    def test_returns_and_primitive_carry(self):
        seen_resonance=False
        for x in range(1,512,2):
            r=t.return_step(x)
            y,word=oracle(x)
            self.assertEqual((r["target"],r["macro_ledger"]["word"]),(y,word))
            self.assertEqual(r["h"],len(word))
            self.assertEqual(r["g"],word[-1]-1)
            self.assertEqual(r["next_h"],t.vp(y+1))
            c=r["ternary_carry"]
            self.assertEqual(c["endpoint_depth"],t.vp(r["next_mantissa"],3))
            if c["extra"]:seen_resonance=True
            if r["compensates"]:
                self.assertLessEqual(r["target_rank"],F(3,4)*r["source_rank"])
            elif r["next_h"]<r["h"]:
                self.assertGreater(r["next_mantissa"],r["mantissa"])
        self.assertTrue(seen_resonance)

    def test_complete_transition_cylinders(self):
        for h,g,j in itertools.product(range(1,5),repeat=3):
            a=t.transition(h,g,j);m=a["modulus"]
            hit=[]
            for u in range(1,m,2):
                r=t.return_step(2**h*u-1,False)
                if (r["g"],r["next_h"])==(g,j):hit.append(u)
            self.assertEqual(hit,[a["residue"]])
            self.assertEqual(t.return_step(2**h*(a["residue"]+m)-1,False)["next_h"],j)
        with self.assertRaises(ValueError):t.compose(((2,1,3),(2,1,2)))

    def test_prefix_cylinder_and_transport(self):
        words=[((1,1,2),(2,2,1)),((2,1,2),(2,1,2)),((2,1,3),(3,1,1))]
        for w in words:
            a=t.compose(w);good=[]
            for u in range(1,a["modulus"],2):
                y=2**w[0][0]*u-1;labels=[]
                for _ in w:
                    r=t.return_step(y,False);labels.append((r["h"],r["g"],r["next_h"]));y=r["target"]
                if tuple(labels)==w:good.append(u)
            self.assertEqual(good,[a["residue"]])
        for n in (1,3,10):
            for b in (0,1):
                w=tuple((2,1+(i+b)%2,2) for i in range(n))
                a=t.realize(w,0,False);v=t.realize(w,1,False)
                self.assertEqual(v["source_mantissa"]-a["source_mantissa"],a["cylinder"]["modulus"])
                self.assertEqual(v["rows"][-1]["next_mantissa"]-a["rows"][-1]["next_mantissa"],2*a["cylinder"]["H"])
                self.assertEqual(tuple(row["compensates"] for row in a["rows"]),tuple(bool((i+b)%2) for i in range(n)))

    def test_fixed_origin_ledger(self):
        for x,n in ((1,3),(3,1),(7,3),(27,17),(871,27),(255,10)):
            r=t.mantissa_tape(x,n,verify=True)
            m=sum(row["transport"]["h"] for row in r["rows"])
            native=virtual_ledger(x,m,forms=False)
            self.assertEqual(r["states"][-1]["x"],native["states"][-1]["x"])
            self.assertEqual(r["states"][-1]["original_gamma"],native["states"][-1]["gamma"])
            for a,b,row in zip(r["states"],r["states"][1:],r["rows"]):
                self.assertEqual(b["weighted_rank"]-a["weighted_rank"],row["weighted_net"])
                self.assertGreater(row["weighted_mantissa_carry"],0)
                self.assertEqual(b["J"]*b["u"]-a["J"]*a["u"],row["weighted_mantissa_carry"])
            self.assertEqual(sum(s["source_purchase"] for s in r["states"]),r["states"][-1]["source_residue"]-1)
        r=t.mantissa_tape(27,17,verify=False)
        self.assertEqual(r["first_root"],17)
        self.assertEqual(r["net"],-13)

    def test_repeat_and_simple_exit(self):
        for u in (*range(1,256,2),*(2**b-1 for b in range(1,65))):
            z=t.simple_bad_exit(u,False);m=z["repetitions"]
            self.assertEqual(m,(t.vp(u+1)-1)//3)
            r=t.mantissa_tape(4*u-1,m+1,verify=False)
            self.assertEqual(r["states"][m]["u"],z["exit_mantissa"])
            self.assertTrue(all((row["transport"]["h"],row["transport"]["g"],row["transport"]["next_h"])==(2,1,2) for row in r["rows"][:m]))
            self.assertNotEqual((r["rows"][m]["transport"]["h"],r["rows"][m]["transport"]["g"],r["rows"][m]["transport"]["next_h"]),(2,1,2))
        self.assertTrue(t.repeat_horizon(((1,1,1),),1)["periodic"])
        for w in (((3,1,3),(3,2,3)),((2,2,2),),((3,3,2),(2,1,3))):
            for u in range(1,64,2):
                r=t.repeat_horizon(w,u)
                if r["periodic"]:continue
                x=2**w[0][0]*u-1;y=x;count=0
                while True:
                    z=y;match=True
                    for label in w:
                        a=t.return_step(z,False)
                        if (a["h"],a["g"],a["next_h"])!=label:match=False;break
                        z=a["target"]
                    if not match:break
                    y=z;count+=1
                self.assertEqual(count,r["count"])

    def test_ternary_replenishment(self):
        for h,g,j in itertools.product(range(1,7),range(1,11),range(1,4)):
            c=t.transition(h,g,j)
            r=t.return_step(2**h*c["residue"]-1,False)
            d=r["ternary_carry"]["endpoint_depth"]
            if not r["compensates"]:
                self.assertLess(d,h)
                self.assertEqual(d,0 if g%2 else 1+t.vp(g,3))
        for h in (1,2,3):
            g=2*3**(h-1)
            for d in (h,h+1,h+4,h+10):
                r=t.resonance_lift(h,g,2,d)
                self.assertEqual(r["ternary_carry"]["endpoint_depth"],d)
                self.assertTrue(r["compensates"])
        with self.assertRaises(ValueError):t.resonance_lift(3,1,2,1)
        self.assertEqual(t.resonance_lift(3,1,2,0)["ternary_carry"]["endpoint_depth"],0)

    def test_compensation_mass_and_bound(self):
        for B in range(1,6):
            s=sum((t.transition(2,g,j)["odd_fraction"] for g,j in itertools.product(range(1,B+1),repeat=2)),F(0))
            self.assertEqual(s,(1-F(1,2**B))**2)
        M=t.compensation_mass(16)
        self.assertLess(M["lower"],F(67,100));self.assertGreater(M["lower"],F(66,100))
        self.assertEqual(M["upper"]-M["lower"],F(1,2**16))
        for x in (1,3,5,7,27,871):
            n=t.compensated_horizon(x)
            self.assertLess(3**n*((x-1)//2),4**n)
            if n:self.assertGreaterEqual(3**(n-1)*((x-1)//2),4**(n-1))
        # fixed u=1, odd h>=3 has g=1 and next h=1.
        for h in range(3,24,2):
            r=t.return_step(2**h-1,False)
            self.assertEqual(r["g"],1)
            # h odd: v2(3**h+1)=2, next_h=1.
            self.assertEqual(r["next_h"],1)
            self.assertEqual(r["next_mantissa"],(3**h+1)//4)
            self.assertFalse(r["compensates"])

if __name__=="__main__":unittest.main()
