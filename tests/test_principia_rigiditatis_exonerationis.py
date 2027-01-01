import unittest, random, sys
from pathlib import Path
from fractions import Fraction as F
from math import gcd
from importlib.util import spec_from_file_location,module_from_spec
p=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_rigiditatis_exonerationis/debt.py"
sp=spec_from_file_location("debt",p);d=module_from_spec(sp);sys.modules[sp.name]=d;sp.loader.exec_module(d)

def literal_step(x):
    z=3*x+1;a=0
    while z%2==0:z//=2;a+=1
    return z,a

def literal_macro(h):
    x=h
    while True:
        x,a=literal_step(x)
        if a>1:break
    y=x;b=c=0
    while (x+1)%3==0:x=(2*x-1)//3;c+=1
    z=y+1
    while z%2==0:b+=1;z//=2
    u=z//3**c
    return x,d.Mark(a-1,b,c,u%6)

def rank_mod(columns,k,p):
    a=[[v[i]%p for v in columns] for i in range(k)]
    r=0
    for j in range(len(columns)):
        f=next((i for i in range(r,k) if a[i][j]),None)
        if f is None:continue
        a[r],a[f]=a[f],a[r];b=pow(a[r][j],-1,p)
        a[r]=[x*b%p for x in a[r]]
        for i in range(k):
            if i!=r:
                m=a[i][j];a[i]=[(x-m*y)%p for x,y in zip(a[i],a[r])]
        r+=1
    return r

class Exoneration(unittest.TestCase):
    def test_full_cylinders_and_independent_replay(self):
        rng=random.Random(824197)
        for _ in range(155):
            L=rng.randrange(1,12);u=rng.randrange(1,60000)*6+rng.choice((1,5))
            h=u*2**L-1;n=rng.randrange(0,8);x=h;marks=[]
            for i in range(n):
                x,m=literal_macro(x);marks.append(m)
            f,q,y=d.mark_source(h,n);self.assertEqual(y,x)
            self.assertEqual(tuple(marks),f["marks"])
            self.assertEqual(f["M"],2**(f["V"]+1)*3**f["H"])
            self.assertEqual(f["H"],max([1]+[1-x["S"] for x in f["rows"]]))
            for p in (0,q,q+17):
                out=d.replay(f,p);h2=out["source"]*2**L-1
                for m in marks:
                    h2,m2=literal_macro(h2);self.assertEqual(m,m2)
                self.assertEqual(h2,out["end"]*2**out["L"]-1)

    def test_pair_uniformity_conditioned_on_resonance(self):
        for k in (0,1,3,7,15):
            f,_,_=d.mark_source(16*3**k-3,1)
            self.assertEqual(f["H"],k+1)
            for r in range(1,7):
                for a in range(1,6):
                    q,M=d.pair_cylinder(f,r,a)
                    self.assertEqual(M,2**(r+a))
                    for v in (q,q+M,q+1):
                        u=f["unit_offset"]+f["unit_slope"]*v
                        _,m=literal_macro(u*2**f["L"]-1)
                        self.assertEqual((m.r,m.a)==(r,a),v%M==q)
        # complete finite residue table, with overflow rank cells retained
        f,_,_=d.mark_source(45,1);B=10;observed={}
        for q in range(2**B):
            u=f["unit_offset"]+f["unit_slope"]*q
            _,m=literal_macro(u*2**f["L"]-1)
            if m.r+m.a<=B:observed[m.r,m.a]=observed.get((m.r,m.a),0)+1
        for (r,a),count in observed.items():self.assertEqual(count,2**(B-r-a))
        self.assertEqual(len(observed),B*(B-1)//2)

    def test_infeasible_marks_and_finite_address_alias(self):
        self.assertIsNone(d.cylinder(1,1,[d.Mark(1,1,9,1)])) # odd r cannot have c>0
        f,q,x=d.mark_source(27,6)
        self.assertEqual(q,0)
        # A different u in same exact cylinder has same labels; source exhaustion not root.
        self.assertNotEqual(d.replay(f,1)["source"],d.replay(f,0)["source"])
        self.assertNotEqual(x,1)

    def test_repeated_expanding_word_exact_bound(self):
        for n in range(1,41):
            u=6*8**n-1;h=4*u-1;m=d.Mark(1,2,0,5)
            bound=d.repetition_bound(u,2,[m])
            self.assertTrue(bound["expanding"]);self.assertEqual(bound["fixed"],-1)
            self.assertEqual(bound["max_repetitions"],n)
            for j in range(n):
                h,mm=literal_macro(h);self.assertEqual(mm,m)
            h,mm=literal_macro(h);self.assertNotEqual(mm,m)
        self.assertIsNone(d.repetition_bound(1,1,[d.Mark(1,1,0,1)])["max_repetitions"])

    def test_fixed_source_debt_and_constants(self):
        for h in range(7,2000,2):
            if (h+1)%3==0:continue
            z=d.expansion_debt(h,5)
            if z["surviving"]:self.assertLess(z["D"],5+3*z["L"])
        c=d.density_constants()
        self.assertEqual(c["theta"],F(10425680000,11218432959))
        self.assertEqual(c["K"],F(4000,2859))
        self.assertLess(d.descent_density_bound(100),F(1,500))
        self.assertLess(d.descent_density_bound(1000,5),d.descent_density_bound(100,5))

    def test_gamma_and_root_frame_control(self):
        for h in (1,3,7,13,27,31,45,63,16*3**12-3):
            f,q,_=d.mark_source(h,5)
            g=d.gamma_marks(f);self.assertEqual(g["filtered"][-1],f["C"])
            c=d.unit_center(f,q);self.assertEqual(c["norm2"],F(1,2**f["V"]))
        f,q,_=d.mark_source(1,9);c=d.unit_center(f,q)
        self.assertEqual(c["norm3"],3**9) # root unit-frame is not root detection

    def test_integral_clock_jets_and_prime_dimensions(self):
        for period in (None,1,2,3,4,6,9,12,15,25,32):
            for k in range(1,12):
                cols=d.cycle_jet(period,k)
                for p in (2,3,5,7):
                    self.assertEqual(k-rank_mod(cols,k,p),d.prime_jet_dimension(period,k,p))
            if period is not None:self.assertEqual(d.cycle_jet(period,2),((0,period),))
            else:self.assertEqual(d.cycle_jet(period,2),())

if __name__=="__main__":unittest.main()
