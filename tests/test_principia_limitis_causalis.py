import sys,unittest,random
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1] /
    "research/2026-12-26/principia_limitis_causalis"))
import limitis as l
import lambda_gamma as lam

class LimitisTests(unittest.TestCase):
    def test_wrapping_and_heat(self):
        w=l.wrapping(7,5)
        self.assertEqual(w["scaled_residue"],[6,20,64,192,512,0])
        self.assertEqual(w["plus"],[6,F(2,3),F(4,9)])
        self.assertEqual(w["minus"],[F(64,81),F(512,81)])
        self.assertEqual(l.borwein_mass(w["plus"],w["N"]),1)
        for x in (1,3,5,7,27,79,2**40-1):
            for n in (1,2,4,8,16):
                w=l.wrapping(x,n)
                for v in (False,True):
                    h=l.heat_enclosure(w,v)
                    self.assertEqual(h["root"],w["x"][-1]==1)
                    self.assertEqual(h["nonroot"],w["x"][-1]!=1)
                for p in (1,2,4):
                    m=l.moment_history(w,p,F(1,2))
                    self.assertEqual(m["moments"]["plus"][-1],sum(b**p for b in w["plus"]))
        self.assertIsNone(l.heat_enclosure(l.wrapping(3,0))["root"])
        self.assertEqual(l.borwein_mass([1,1],F(1)),F(3,4))
        self.assertEqual(l.borwein_mass([1,1],F(3,2)),F(15,16))
        self.assertEqual(l.borwein_mass([1],F(1,2)),F(1,2))
        self.assertEqual(l.borwein_mass([],0),1)

    def test_finite_observer_and_lasso(self):
        q=F(7,8)
        for tau in (0,1,5):
            for p in (1,2,3,7):
                prefix=tuple(range(10,10+tau+p))
                mass=l.exact_periodic_mass(prefix,tau,p,q)
                E=sum(v*v for v in mass.values())
                self.assertEqual(sum(mass.values()),1)
                self.assertEqual(E,l.energy_lasso(tau,p,q))
                xs=prefix+prefix[tau:]*18
                b=l.gamma_window(xs,q)
                self.assertLessEqual(b["energy"][0],E)
                self.assertGreaterEqual(b["energy"][1],E)
                for k in range(1,12):
                    self.assertEqual(l.gamma_lag_return(prefix,tau,p,q,k),q**tau if k%p==0 else 0)
        xs=[7,11,17,13,5,1]
        mass=l.exact_periodic_mass(xs,5,1,q)
        self.assertEqual(mass[1],q**5)
        self.assertEqual(l.energy_lasso(5,1,q),l.baseline(q)+(1-l.baseline(q))*q**10)

    def test_escape_and_alias(self):
        q=F(3,4);e=l.baseline(q)
        for n in (1,10,40):
            b=l.gamma_window(list(range(2,n+2)),q)
            self.assertLessEqual(b["energy"][0],e)
            self.assertGreaterEqual(b["energy"][1],e)
            self.assertEqual(b["root"][0],0)
        # Root-looking residues of distinct states can fake a recurring aperture.
        self.assertEqual(l.gamma_window([1]*20,q)["energy"][0],(1-q**20)**2)
        self.assertLess(l.gamma_window([1+81*j for j in range(20)],q)["energy"][0],e)

    def test_cyclic_gamma(self):
        for p in (1,2,3,5,8):
            for s in (1,2,3):
                q=F(5,7);cyc=l.cyclic_gamma(q,p,s)
                window=l.gamma_window([j%p for j in range(90)],q,s)
                for j in range(p):
                    self.assertLessEqual(window["mass"][j],cyc[j])
                    self.assertGreaterEqual(window["mass"][j]+window["tail"],cyc[j])
                self.assertEqual(sum(cyc),1)

    def test_cycle_bound_and_guard(self):
        for p in range(1,101):
            m=l.period_minimum_bound(p);P=2**(3**p).bit_length()
            self.assertTrue(m==0 or P*m**p<=(3*m+1)**p)
            self.assertGreater(P*(m+1)**p,(3*(m+1)+1)**p)
        g=l.cycle_guard(100)
        self.assertTrue(g["excluded"]);self.assertFalse(g["unresolved"])
        self.assertEqual(g["max_minimum"],3342)
        self.assertGreater(l.cycle_threshold(2,F(9,10)),l.cycle_threshold(101,F(9,10)))

    def test_inverse_hostile_fixed_q(self):
        xs=l.inverse_root_chain(40)
        q=F(1,2)
        for i,x in enumerate(xs):
            w=l.orbit_prefix(x,i+1)
            self.assertEqual((w["tau"],w["period"],w["repeat"]),(i,1,1))
            self.assertEqual(l.exact_periodic_mass(w["prefix"],i,1,q)[1],q**i)

    def test_actual_anchor_and_talisman(self):
        src=list(l.DB.CC.talisman_rows(l.DB.TC.SK.CT.birth_bound(4)))[-1]
        for x in (1,5,7,27,79):
            if x%3==0:continue
            a,b=l.anchor_and_talisman(l.wrapping(x,10),src)
            self.assertEqual(b["decoded"],2**a["V"]*(a["y1"]-1))
        for d in (81,-81):
            b=l.DB.masked_seam(d,81,src,81,9)
            self.assertEqual((b["odd"],b["decoded"]),(0,d))

    def test_lambda_gamma(self):
        for q in (1,2,3):
            for s in (0,1,2,3):
                nf,steps=lam.gamma(s,q,[1,2,1])
                self.assertEqual(nf,l.GC.apply(s,F(q),[1,2,1]))
        self.assertEqual(lam.step(lam.OMEGA),lam.OMEGA)
        self.assertIsNone(lam.norm(lam.OMEGA,20)[0])

if __name__=="__main__":unittest.main()
