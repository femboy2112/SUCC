import unittest, sys, random
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
p=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_refinementis_newtonianae/refinement.py"
s=spec_from_file_location("refinement",p);n=module_from_spec(s);sys.modules[s.name]=n;s.loader.exec_module(n)

def step(x):
    y=3*x+1;a=0
    while y%2==0:y//=2;a+=1
    return y,a

def macro(h):
    x=h;L=0
    while True:
        x,A=step(x);L+=1
        if A>1:break
    y=x;c=0
    while (x+1)%3==0:x=(2*x-1)//3;c+=1
    v=y+1;a=0
    while v%2==0:a+=1;v//=2
    return x,L,A-1,a,c,(v//3**c)%6

def literal_survivors(B,N):
    out=[]
    for h in range(3,B+1,2):
        if (h+1)%3==0:continue
        x=h
        for _ in range(N):
            x=macro(x)[0]
            if x<h:break
        else:out.append(h)
    return tuple(out)

class NewtonTests(unittest.TestCase):
    def test_doubled_digits(self):
        for p in (2,3):
            for A in range(-23,24):
                if A%p==0:continue
                for k in (1,2,3,7,17,65,129):
                    x,t=n.newton_inverse(A,p,k)
                    self.assertEqual(x,pow(A,-1,p**k))
                    self.assertLessEqual(len(t),k.bit_length()+1)
                    for (a,u),(b,v) in zip(t,t[1:]):
                        self.assertEqual(b,min(k,2*a))
                        self.assertEqual((1-A*v-(1-A*u)**2)%p**b,0)
        with self.assertRaises(ValueError):n.newton_inverse(6,3,10)

    def test_static_and_record_refinement(self):
        rng=random.Random(203341)
        for _ in range(180):
            L=rng.randrange(1,9);u=6*rng.randrange(1,10000)+rng.choice((1,5))
            f,q,_=n.D.mark_source(u*2**L-1,rng.randrange(0,6))
            for r,a in ((1,1),(2,1),(4,2),(2,3)):
                z=n.refine(f,r,a)
                for j in (0,1,9):
                    u0=z["U"]+z["M"]*j
                    h=u0*2**f["L0"]-1
                    for _ in f["marks"]:h=macro(h)[0]
                    h2,L2,r2,a2,c2,sigma=macro(h)
                    self.assertEqual((r2,a2),(r,a))
                    if z["record"]:
                        g=c2-z["E"];self.assertGreaterEqual(g,0)
                        res=n.lift_record(f,z,g,sigma);p=(u0-res["child"]["U"])//res["child"]["M"]
                        self.assertEqual(u0,res["child"]["U"]+res["child"]["M"]*p)
                        self.assertEqual(n.D.replay(res["child"],p)["end"],n.R.rail(h2)["u"])
                    else:
                        self.assertEqual((c2,sigma),(z["c"],z["residue"]))
                        self.assertEqual(n.D.replay(z["child"],j)["end"],n.R.rail(h2)["u"])

    def test_record_shell_partition(self):
        f=n.D.cylinder(1,5,());z=n.refine(f,2,1);self.assertTrue(z["record"])
        for g in range(13):
            for s in (1,5):
                r=n.lift_record(f,z,g,s)
                self.assertEqual(r["child"]["H"],f["H"]+1+g)
                self.assertEqual(n.shell_projector(z["record_offset"],r["j"],g),1)
                self.assertEqual(n.shell_projector(z["record_offset"],r["j"],g+1),0)
        K=3**7;hist=[sum(n.shell_projector(z["record_offset"],j,g) for j in range(K)) for g in range(7)]
        self.assertEqual(hist,[2*3**(6-g) for g in range(7)])
        self.assertEqual(K-sum(hist),1)

    def test_pointwise_clock_and_record_gate(self):
        for h in range(3,1500,2):
            if (h+1)%3==0:continue
            x=h;S=0;H=1
            for i in range(1,9):
                x,L,_,_,c,_=macro(x);S+=L-c;H=max(H,1-S)
                if x<h:break
                self.assertGreater(S,i);self.assertEqual(H,1)
        root=n.D.mark_source(1,5)[0];self.assertEqual(root["S"],5)
        self.assertNotIn(1,n.sources(n.compile_survivors(21,2)))

    def test_complete_pruned_survivors(self):
        for B in (35,101,257,1001,4097):
            r=n.compile_survivors(B,12)
            self.assertEqual(n.sources(r),literal_survivors(B,12))
            self.assertEqual(r["receipt"][-1]["candidates"],len(n.sources(r)))
        r=n.compile_survivors(1001,5)
        for row in r["receipt"][1:]:
            self.assertGreaterEqual(row["tested_pairs"],row["record_prunes"]+row["clock_prunes"]+row["inequality_prunes"])

    def test_native_gamma_and_centered_refinement(self):
        f,q,_=n.D.mark_source(27,4)
        z=n.refine(f,1,2)
        deck=n.lift_record(f,z,2,5)["child"] if z["record"] else z["child"]
        t=n.D.gamma_marks(deck)
        self.assertEqual(t["filtered"][-1],deck["C"])
        for j in (0,2,13):
            x=n.D.replay(deck,j)
            self.assertEqual(deck["P"]*x["end"],deck["Q"]*x["source"]+deck["C"])

    def test_global_ternary_stabilization(self):
        for h in range(1,1000,2):
            if (h+1)%3==0:continue
            z=n.global_clock(h,25)
            self.assertLessEqual(max([1]+[r["H"] for r in z["rows"]]),z["H_bound"])
        for k in (0,1,7,16,40,128):
            h=16*3**k-3;z=n.global_clock(h,4)
            self.assertEqual(z["rows"][0]["H"],k+1)
            self.assertGreaterEqual(z["H_bound"],k+1)
        z=n.global_clock(1,6)
        self.assertEqual([r["escrow"] for r in z["rows"]],[2]*6)
        z=n.global_clock(27,40)
        self.assertTrue(all(b["escrow"]<=a["escrow"] for a,b in zip(z["rows"],z["rows"][1:])))

    def test_record_trigger_formula(self):
        for L in range(1,5):
            rho=n.trigger_bound(L);r=2*3**(L-1)
            low=sum((F(1,2**m) for m in range(r,r*9+1,r) if m%(3*r)),F(0))
            self.assertLess(low,rho);self.assertLessEqual(rho,F(20,63))
        self.assertEqual(sum((n.record_jump_mass(j) for j in range(1,12)),F(0)),1-F(1,3**11))

if __name__=="__main__":unittest.main()
