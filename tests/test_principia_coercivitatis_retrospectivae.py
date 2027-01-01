import unittest, random, sys
from pathlib import Path
from fractions import Fraction
from math import comb, gcd
from importlib.util import spec_from_file_location,module_from_spec
p=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_coercivitatis_retrospectivae/coercivity.py"
sp=spec_from_file_location("coercivity",p);c=module_from_spec(sp);sys.modules[sp.name]=c;sp.loader.exec_module(c)

def literal(m,n,add=1):
    a=[];xs=[m]
    for _ in range(n):
        x=3*(2*m+1)+add;k=0
        while x%2==0:x//=2;k+=1
        m=(x-1)//2;xs.append(m);a.append(k)
    return xs,tuple(a)

class Coercivity(unittest.TestCase):
    def test_totient_and_jet(self):
        for q in range(1,60):
            self.assertEqual(c.totient(q),sum(gcd(a,q)==1 for a in range(1,q+1)))
            for n in range(-5,6):
                self.assertEqual(c.ramanujan(q,n),sum(d*c.mobius(q//d) for d in range(1,q+1) if q%d==0 and n%d==0))
        for m in range(100):
            xs,w=literal(m,8)
            for k in range(9):
                for i in range(9-k):
                    self.assertEqual(c.ramanujan_jet(xs,i,k),c.R.jet(xs,i,k))

    def test_inverse_complete_unbounded_valuations(self):
        rng=random.Random(90182)
        for _ in range(90):
            B=rng.randrange(1,100);b=rng.randrange(7)
            m=rng.randrange(B+1);y=literal(m,b)[0][-1]
            expect=tuple((z,literal(z,b)[1]) for z in range(B+1) if literal(z,b)[0][-1]==y)
            self.assertEqual(c.inverse_sources(y,B,b),expect)
        # depth one, a=37; a fixed valuation cap would erase this ancestor
        from math import gcd
        a=37;w=c.PP.word((a,));m=w.U
        self.assertIn((m,(a,)),c.inverse_sources(w.W,m,1))

    def test_exact_wait_against_literal(self):
        B=120;N=9;result=c.complete_wait_window(B,N)
        tape=[literal(m,N)[0] for m in range(B+1)]
        for m in range(1,B+1):
            first=next((n for n in range(1,N+1) if any(tape[m][n] in tape[z][:n+1] for z in range(m))),None)
            self.assertEqual(result["hits"].get(m,{}).get("a"),first)
        for m,r in result["hits"].items():
            self.assertLess(r["z"],m);self.assertEqual(r["delta"],0)
            self.assertEqual(literal(m,r["a"])[0][-1],literal(r["z"],r["b"])[0][-1])
        for m,p in result["powers"].items():self.assertEqual(literal(m,p)[0][-1],0)

    def test_optimal_power_against_exhaustive(self):
        B=100;N=8;r=c.optimal_window(B,N)
        tape=[literal(m,N)[0] for m in range(B+1)]
        powers={0:0}
        for m in range(1,B+1):
            costs=[a+max(0,powers[z]-b) for a in range(1,N+1)
                   for z in range(m) if z in powers
                   for b in range(a+1) if tape[m][a]==tape[z][b]]
            if costs:powers[m]=min(costs)
        self.assertEqual(r["powers"],powers)
        for m,p in powers.items():
            self.assertEqual(literal(m,p)[0][-1],0)
            if p:self.assertNotEqual(literal(m,p-1)[0][-1],0)

    def test_maximal_shadow_wait(self):
        B=255;result=c.complete_wait_window(B,8)
        for n in range(1,9):
            m=2**n-1;xs,w=literal(m,n)
            self.assertEqual(w,(1,)*n)
            self.assertEqual(c.signed_max_gap(m,w),0)
            self.assertGreater(2*xs[-1]+1,c.envelope(m,n))
            self.assertGreater(result["hits"].get(m,{}).get("a",9),n)
        for m in range(1,100):
            xs,w=literal(m,7)
            for j in range(8):
                self.assertGreaterEqual(c.signed_max_gap(m,w[:j]),0)

    def test_general_maximal_rail(self):
        for b in (1,3,5,7,101,2**70+1):
            for a in range(1,65):
                m=b*2**(a-1)-1;r=c.maximal_rail(m)
                xs,w=literal(m,a)
                self.assertEqual((r["b"],r["a"]),(b,a))
                self.assertEqual(w,(1,)*(a-1)+(r["next_valuation"],))
                self.assertEqual(2*xs[-1]+1,r["discharge"])
                self.assertEqual(c.signed_max_gap(m,w[:-1]),0)
        self.assertRaises(ValueError,c.signed_max_gap,3,(2,))

    def test_quaternary_discharge_witness(self):
        for m in range(1,400):
            row=c.discharge_witness(m);rail=row["rail"];z=row["smallest_source"]
            y=rail["rail_end"];d=rail["discharge"]
            self.assertEqual(literal(z,1)[0][-1],(d-1)//2)
            # All smaller immediate ancestors are excluded by exact inverse search.
            if z:self.assertEqual(c.inverse_sources((d-1)//2,z-1,1),())
            if row["strict"]:
                self.assertEqual(row["certificate"]["delta"],0)
                self.assertEqual(literal(m,rail["a"])[0][-1],literal(z,1)[0][-1])
        self.assertEqual(c.discharge_witness(6)["smallest_source"],1) # 13 -> 5 <- 3
        self.assertEqual(c.discharge_witness(2)["smallest_source"],0) # 5 -> 1 <- 1

    def test_gamma_wait_polynomial(self):
        for s in range(1,6):
            for N in range(20):
                for w in (None,1,4,22):
                    r=c.gamma_survival(w,N,s)
                    if w is None or N<w:self.assertEqual(r["normalized"],1)
                    else:
                        self.assertLess(r["normalized"],1)
                        self.assertLessEqual(r["normalized"],Fraction(s*w,N+1))
    def test_integer_cycle_control(self):
        # Positive-integer 3x+5: 1 is fixed and 5 is a separate fixed point.
        self.assertEqual(literal(0,4,5)[0],[0]*5)
        self.assertEqual(literal(2,8,5)[0],[2]*9)
        self.assertEqual(c.return_prefix(literal(2,8,5)[0]),c.cycle_return_coefficients(1,8))
        self.assertEqual(c.return_prefix(list(range(1,10))), (0,)*8)
        self.assertEqual(c.return_prefix([0]*9),(0,)*8)

if __name__=="__main__":unittest.main()
