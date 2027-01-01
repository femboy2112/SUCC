from dataclasses import replace
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from random import Random
import sys
import unittest

p=Path(__file__).resolve().parents[1]/"research/2026-12-30/principia_recyclationis_horizontis/recycling.py"
s=spec_from_file_location("rh_recycling_tests",p);m=module_from_spec(s)
sys.modules[s.name]=m;s.loader.exec_module(m)


def step(x):
    y=3*x+1;a=0
    while y%2==0:y//=2;a+=1
    return y,a


def forward(end,cap,n):
    ans={}
    for z in range(1,cap+1,2):
        y=z;labels=[]
        for j in range(n+1):
            if y==end:ans[z,j]=tuple(labels)
            y,a=step(y);labels.append(a)
    return ans


class HorizonRecycling(unittest.TestCase):
    def test_complete_inverse_census_against_literal_forward(self):
        for cap in (1,7,23,63):
            for end in range(1,94,2):
                for n in (0,1,3,6):
                    hs=m.inverse_census(end,cap,n)
                    actual={(a.source,a.depth):a.labels for a in hs}
                    self.assertEqual(actual,forward(end,cap,n))
        # No inverse arrows into multiples of 3; the length-zero arrival survives.
        self.assertEqual([(a.source,a.depth) for a in m.inverse_census(21,23,6)],[(21,0)])

    def test_admission_phase_and_seam_carry(self):
        for z,n in ((1,5),(3,6),(7,9),(27,12),(31,7),(79,9)):
            H=m.admission_tape(z,n)
            y=z
            for j,row in enumerate(H):
                literal=forward(y,z,j)
                self.assertEqual(set(row["marks"]),{(s,j-k) for s,k in literal})
                self.assertEqual(row["least"],min(s for s,k in literal))
                b=m.bank_cut(z,j)
                self.assertEqual(b["least"],row["least"])
                self.assertEqual(b["receipt"]["odd_residual"],0)
                self.assertEqual(b["receipt"]["half_residual"],0)
                y,a=step(y)
        d=m.bank_cut(27,37)
        self.assertEqual(d["least"],15)
        self.assertGreater(d["receipt"]["source_credit"],0)
        self.assertNotEqual(d["receipt"]["left"].word.C,d["receipt"]["right"].word.C)

    def test_rank_drop_selector_complete_against_literal(self):
        # Different origin classes, all legal dyadic rescalings, both acceptance/rejection.
        accepted=rejected=0
        for x in range(3,512,4):
            fs,_=m.EA.history((x-1)//2,12)
            for d in range(1,m.RHB.vp(x+1,2)):
                z=(x+1)//2**d-1
                y=z;rank=0
                for f in fs[1:]:
                    y,a=step(y);rank+=a
                    got=m.rescale_selector(f,d)
                    expected=y==f.x and rank==f.word.V-d
                    self.assertEqual(got["accepted"],expected)
                    if expected:
                        accepted+=1
                        self.assertEqual(got["receipt"]["odd_credit"],x-z)
                    else:rejected+=1
        self.assertGreater(accepted,100);self.assertGreater(rejected,100)

    def test_leading_switch_exact_family_and_mutation(self):
        hits=misses=0
        for x in range(3,2048,4):
            a=m.leading_switch(x)
            if a["a"]>=3:
                hits+=1
                self.assertEqual(a["selectors"][0]["word"].labels,
                                 (1,)*(a["L"]-1)+(2,a["a"]-2))
            else:misses+=1
            self.assertEqual([v["d"] for v in a["selectors"] if v["accepted"]],
                             [1] if a["a"]>=3 else [])
        self.assertGreater(hits,100);self.assertGreater(misses,100)
        f=m.leading_switch(3)["frame"]
        with self.assertRaises((ValueError,AssertionError)):
            m.rescale_selector(replace(f,B=f.B+1),1)

    def test_modular_lift_symbolic_and_actual_silent_family(self):
        for R in range(1,129):
            p=m.silent_parameters(R)
            self.assertEqual(pow(3,p["L"]+2,p["modulus"]),p["residue"])
            self.assertEqual(pow(3,p["period"],p["modulus"]),1)
            self.assertNotEqual(pow(3,p["period"]//2,p["modulus"]),1)
        for R in range(1,9):
            d=m.silent_prefix(R);L=d["parameters"]["L"];x=d["source"];N=d["cut"]
            self.assertEqual(d["exhaustion"],L)
            self.assertEqual(d["pulse"].binary_recharge,R)
            self.assertEqual(d["pulse"].ternary_loss,2)
            self.assertTrue(all(f.q==0 for f in d["frames"][L:]))
            a=m.inverse_census(d["terminal"],x,N)
            self.assertEqual([(r.source,r.depth) for r in a],[(x,N)])
            if R in (1,3): # independent complete finite source census at every cut
                y=x
                for j in range(N+1):
                    self.assertEqual(set(forward(y,x,j)),{(x,j)})
                    y,_=step(y)

    def test_paid_aperture_unbounded_silent_recharge_alias(self):
        a=m.silent_prefix(5);b=m.silent_prefix(8)
        epoch=m.RHB.first_birth(3,4)
        u=m.RHB.paid_aperture(a["pulse"],4,4,epoch)
        v=m.RHB.paid_aperture(b["pulse"],4,4,epoch)
        self.assertEqual(u["binary"],v["binary"])
        self.assertEqual(u["ternary"],v["ternary"])
        self.assertEqual(u["aperture"],v["aperture"])
        self.assertTrue(u["after2"]["censored"] and v["after2"]["censored"])
        self.assertNotEqual(a["pulse"].binary_recharge,b["pulse"].binary_recharge)
        self.assertFalse(u["authenticated_merger"] or v["authenticated_merger"])
        with self.assertRaises(ValueError):m.RHB.paid_aperture(a["pulse"],4,4,epoch-1)
        with self.assertRaises(ValueError):
            m.RHB.paid_aperture(replace(a["pulse"],carry=a["pulse"].carry+1),4,4,epoch)

    def test_completed_run_recharge_and_censoring(self):
        rng=Random(622063)
        cases=[(27,42),(703,64),(10087,82),(31,7),(8191,18)]
        cases += [(2*rng.randrange(1,2**24)+1,rng.randrange(5,32)) for _ in range(80)]
        resolved=censored=0
        for x,n in cases:
            t=m.RHB.self_lag(x,1,n)
            marks=m.completed_run_recharges(t)
            clock=m.lag_one_clock(t)
            if clock is not None:
                self.assertEqual(clock["A"]+clock["J"]+clock["u0"]-clock["u"],clock["V"])
            self.assertEqual(sum(r["actual_recharge"] for r in marks),t.recharge2)
            for r in marks:
                if r["censored"]:censored+=1
                else:
                    resolved+=1
                    self.assertEqual(r["actual_recharge"],
                        r["label"]*(r["observed_run"]-1)+min(r["label"],r["next_label"]))
        self.assertGreater(resolved,100);self.assertGreater(censored,0)
        with self.assertRaises(ValueError):m.completed_run_recharges(m.RHB.self_lag(27,2,10))


if __name__=="__main__":unittest.main()
