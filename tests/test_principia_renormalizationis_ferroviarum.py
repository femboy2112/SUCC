import unittest, random, sys
from pathlib import Path
from fractions import Fraction as F
from importlib.util import spec_from_file_location,module_from_spec
p=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_renormalizationis_ferroviarum/rail.py"
sp=spec_from_file_location("rail",p);r=module_from_spec(sp);sys.modules[sp.name]=r;sp.loader.exec_module(r)

def step(x):
    y=3*x+1;a=0
    while y%2==0:y//=2;a+=1
    return y,a

def literal(x,n):
    for _ in range(n):x=step(x)[0]
    return x

def reference(h):
    x=h;n=0
    while True:
        x,a=step(x);n+=1
        if a!=1:break
    y=x;c=0
    while (x+1)%3==0:
        x=(2*x-1)//3;c+=1
    return x,y,n,a-1,c

class RailTests(unittest.TestCase):
    def test_bidirectional_partition(self):
        for x in range(1,5000,2):
            v=r.rail(x);self.assertEqual(literal(v["head"],v["c"]),x)
            self.assertEqual(literal(x,v["a"]-1),v["tail"])
            self.assertEqual(r.rail(v["head"])["c"],0)
            for other in (v["head"],v["tail"]):
                q=r.rail(other);self.assertEqual((q["u"],q["L"]),(v["u"],v["L"]))

    def test_complete_expansion_menu_and_ceiling(self):
        for h in range(1,15000,2):
            if (h+1)%3==0:continue
            e=r.transition(h);self.assertEqual((e["h_next"],e["y"],e["L"],e["r"],e["c_next"]),reference(h))
            self.assertEqual(e["h_next"]>h,e["L"]>=r.expansion_threshold(e["r"]))
            # Independent integer ceiling and real forward tail path.
            v=e["lambda_"]*(h+1)
            self.assertEqual(-(-v.numerator//v.denominator),e["h_next"]+1)
            self.assertEqual(literal(e["tail"],e["a_next"]),e["next_tail"])
            if e["w"]<=0:self.assertLess(e["y"],h)

    def test_resonance_and_unbounded_negative_clock(self):
        for k in range(60):
            h=16*3**k-3;e=r.transition(h)
            self.assertEqual((e["L"],e["r"],e["c_next"],e["w"],e["a_next"]),(1,2,k+1,-k,1))
            self.assertEqual(e["h_next"],2**(k+2)-1)
        for r0 in range(1,100):
            self.assertEqual(r.nu(r0),r.valuation(2**r0-1,3))

    def test_marked_and_mutation(self):
        for h in (1,3,13,45,7,27,31,63,16*3**8-3):
            e=r.marked_transition(h)
            self.assertEqual(e["seam"]["delta"],0)
            self.assertEqual(e["seam"]["end"],e["edge"]["y"])
        self.assertRaises(ValueError,r.verify_paths,45,(3,),7,(1,))
        self.assertRaises(ValueError,r.transition,5)

    def test_common_history_and_gamma_clocks(self):
        for x in (1,3,5,7,27,31,63,101,255,3**9*2-1):
            for N in (0,1,4,8):
                t=r.history(x,N,marked=N<=4)
                self.assertEqual(literal(x,t["A"]),t["common"])
                self.assertEqual(literal(t["final_head"],t["final_phase"]),t["common"])
                self.assertEqual(t["S"],t["A"]+t["initial_phase"]-t["final_phase"])
                self.assertEqual(t["V"],t["A"]+t["R"])

    def test_distinct_carry_envelope(self):
        x=27;checked=0
        for n in range(1,20):
            t=r.history(x,n)
            ys=[e["y"] for e in t["edges"]]
            if len(set(ys))==len(ys) and all(y>=x for y in ys):
                d=r.carry_bound(t,x);self.assertLessEqual(d["product"]**2,d["square_bound"])
                checked+=1
        self.assertGreater(checked,0)
        self.assertRaises(ValueError,r.carry_bound,r.history(1,3),3)

    def test_density_interval_exact(self):
        old=F(0)
        for n in range(1,31):
            lo,hi=r.expanding_density(n)
            self.assertGreater(lo,old);self.assertGreater(hi,lo);old=lo
            if n>=6:self.assertLess(hi,F(271,1000))
        # For r=1 threshold L=2; r=2 threshold L=5.
        self.assertEqual([r.expansion_threshold(i) for i in (1,2,3,4)],[2,5,6,8])

    def test_fixed_screen(self):
        self.assertEqual(r.fixed_candidates(128)["heads"],[1])
        for h in range(1,5000,2):
            if r.rail(h)["c"]:continue
            self.assertEqual(r.transition(h)["h_next"]==h,h==1)

    def test_head_window(self):
        result=r.head_descent_window(1001,60)
        self.assertFalse(result["unresolved"])
        for h,p in result["powers"].items():
            self.assertEqual(literal(h,p),1)
            if p:self.assertNotEqual(literal(h,p-1),1)
        for h,e in result["hits"].items():self.assertEqual(literal(h,e["A"]),literal(e["z"],e["b"]))

if __name__=="__main__":unittest.main()
