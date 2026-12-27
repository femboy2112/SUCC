"""Independent controls for the joint ledger and the post-exhaustion theorem."""
from fractions import Fraction as F
import importlib.util
from itertools import product
from pathlib import Path
import unittest


HERE = Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_synthesis_arithmeticae"


def module(name):
    spec = importlib.util.spec_from_file_location("synthesis_"+name,HERE/(name+".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P, T, B = map(module, ("press","tail","crossing"))


class JointLedger(unittest.TestCase):
    def test_ledger_mutants(self):
        t = P.ledger([83,47,121,91,103,175,445],lag=2)
        self.assertTrue(t["faithful"] and P.verify(t))
        self.assertEqual(sum(r["score"] for r in t["rows"]),28)
        for r,k in [(t["rows"][2],"winding"),(t["rows"][0]["joint"],"q"),
                    (t["rows"][1]["cut"],"prefix_high"),(t["rows"][0]["local"][0]["phase"],"wrap"),
                    (t["anchor"],"anchor"),(t["emission"][0]["transport"],"deck")]:
            r[k] += 1
            self.assertFalse(P.verify(t))
            r[k] -= 1

    def test_false_seams_and_zero_end(self):
        for d in (1,2,3,4):
            t = P.ledger([1,9],1,lag=0,depth=d)
            self.assertFalse(t["faithful"])
            self.assertEqual([r["current_crt"]["lifted"] for r in t["rows"]],[32,0])
            self.assertEqual([r["joint"] for r in t["rows"]],[None,None])
            self.assertEqual(t["rows"][0]["local"][0]["phase"]["anchor"],21)

    def test_merger_and_direct(self):
        t = P.ledger([79],lag=3)
        self.assertTrue(P.M.verify(t["rows"][0]["joint"]["merger"]))
        t = P.ledger([55],lag=0)
        self.assertTrue(t["rows"][0]["joint"]["direct"])
        self.assertEqual(t["supplied"]["rows"][0]["J"],0)
        self.assertGreater(t["rows"][0]["score"],0)

    def test_signed_aliases(self):
        src = P.C.RX.source_port(2)
        left = P.crt([405,-360],src,2)
        right = P.crt([360,-405],src,2)
        self.assertEqual([r["low"] for r in left["primes"]],[0,0])
        self.assertEqual([r["low"] for r in right["primes"]],[0,0])
        self.assertEqual([left["lifted"],right["lifted"]],[45,-45])

    def test_exact_replay_independent(self):
        for x in (37,115,127,141,253,1013,8063,99991):
            t = P.ledger([x])
            row = t["rows"][0]
            self.assertTrue(P.verify(t))
            z = x
            for q in row["local"]:
                z = 3*z+1
                while z%2 == 0:
                    z //= 2
                self.assertEqual(z,2*(q["H"]*q["q"]+q["W"])+1)
            a,k,c = row["cut"]["total"]
            self.assertEqual((z << a)-3**k*x,c)

    def test_near_crossing_and_root(self):
        x,w = 165,()
        for _ in range(17):
            x,a = P.M.step(x)
            w += (a,)
        p,h,c,u,v = P.M.mark(w)
        self.assertEqual((p,h,c,x),(134217728,129140163,1106233681,167))
        self.assertEqual(max(0,(v-u)//(p-h)+1),1)
        self.assertEqual(P.M.step(165)[0],31)
        self.assertEqual(P.ledger([1])["rows"][0]["joint"]["margin"],0)

    def test_refinement_bound(self):
        for bank in ([],[83,47,121,91,103,175,445],[47,121,91,103,351,83],
                     range(33,600,2),range(33,1200,2)):
            d = P.refine(bank)
            self.assertEqual(d["verdict"],"finite_potential")
            self.assertEqual(len(d["rounds"]),d["mask"].bit_count())
            self.assertIsNotNone(P.C.finite_credit([e[:3] for e in d["edges"]]))
            for r in d["rounds"]:
                self.assertFalse(r["tape"]["faithful"])
                self.assertGreater(sum(e[2] for e in r["edges"]),0)

    def test_bipolar_loss(self):
        # x=103 has positive raw growth while 2^A/4^K*(y-1) decreases.
        d = P.ledger([103])["rows"][0]["joint"]
        self.assertLess(d["normalized"],102)
        self.assertLess(d["margin"],0)

    def test_quotient_exhaustion(self):
        for n in range(1,80):
            p,h,_,u,v = P.M.mark((1,)*n)
            self.assertEqual((u,v),(p-1,h-1))
        with self.assertRaises(ValueError):
            P.rectangles(7,(2,))


class LateCuts(unittest.TestCase):
    def test_inverse_tree_exhaustive(self):
        pool = {}
        for d in range(2,13):
            for bits in product((0,1),repeat=d-2):
                # Each subset of cuts 2..d-1 defines a trimmed composition.
                cuts = [0]+[i for i,on in enumerate(bits,2) if on]+[d]
                w = tuple(y-x for x,y in zip(cuts,cuts[1:]))
                v = F(-1)
                for a in w:
                    v = (3*v+1)/(1 << a)
                self.assertEqual(T.pole(w),(v.numerator*2,d))
                pool.setdefault(v,[]).append(w)
        self.assertEqual(sum(map(len,pool.values())),2047)
        for words in pool.values():
            for w in words:
                alternative = T.longer(w)[1]
                self.assertEqual(alternative is None,len(w)==max(map(len,words)))

    def test_arbitrary_tail_and_height(self):
        for w in [(),(1,2)*175,(12,6,48),(3,2,2,1,1,17),(1,)*128]:
            for lag in (0,4,13):
                d = T.protected(w,lag)
                self.assertTrue(T.verify_lift(d["word"],lag,13,d["r"]+d["period"]))
                self.assertFalse(T.verify_lift(d["word"],lag,13,d["r"]+1))
                self.assertEqual(d["consumed_by"],d["r"]+2)
        with self.assertRaises(ValueError):
            T.protected((18,7),2,padding=6)

    def test_full_positive_trajectory(self):
        d = T.protected((1,2),1)
        x = (13 << d["r"])-1
        w = (1,)*(d["r"]-1)+d["word"]
        y = P.M.replay(x,w)
        self.assertIsNone(P.M.inverse_search(x,y,len(w)+1))
        self.assertGreater(y,x)
        for i in (d["r"]+1,d["r"]+2,len(w)):
            p,h,c,u,v = P.M.mark(w[:i])
            self.assertEqual((x-1)//(2*p),int(i<d["r"]+2))

    def test_positive_discriminator(self):
        for r in (95,223,991):
            x = 2**r-1
            left = (1,)*(r-1)+(2,6,1)
            right = (1,)*(r-2)+(4,1,1,3)
            self.assertEqual(P.M.replay(x,left),P.M.replay((x-1)//2,right))
        self.assertEqual(T.longer((2,6,1))[1],(4,1,1,3))
        self.assertIsNone(T.longer((2,6))[1])

    def test_expanding_padding_constant(self):
        for n in (1,8,32):
            data = T.protected((1,2)*n,6,padding=6)
            self.assertEqual(F(*data["normalized_carry"]),5*(1-F(8,9)**n))
            self.assertIsNone(T.longer(data["word"][:13])[1])


class SelectedFloors(unittest.TestCase):
    def test_ternary_bank_vs_finite_words(self):
        for g in range(1,5):
            expected = dict.fromkeys((i for i in range(3**g) if i%3),F(1))
            for k in range(1,g+1):
                for w in product(range(1,2*g+1),repeat=k):
                    p,h,c,*_ = P.M.mark(w)
                    if h > p:
                        for j in range(c*pow(p,-1,h)%h,3**g,h):
                            expected[j] = max(expected[j],F(h,p))
            self.assertEqual(B.ancestor_floor(g),expected)

    def test_crossing_ablation(self):
        for mode,v in [("binary",54),("origin",57),("joint",65)]:
            data = B.floors(10,2,10**6,mode)
            self.assertTrue(B.bound(data,v)[0])
            self.assertFalse(B.bound(data,v+1)[0])

    def test_fourteen_bit_crossing(self):
        data = B.floors(14,1,10**6)
        self.assertEqual(B.bound(data,114),(True,16128))
        self.assertFalse(B.bound(data,115)[0])


    def test_earned_trits(self):
        data = B.floors(14,1,10**6,"sewn")
        for t,m in [((3,2),123),((1333,1000),36),((9,8),3)]:
            self.assertTrue(B.bound(data,m,t)[0])
            self.assertFalse(B.bound(data,m+1,t)[0])


O = module("occupation")


class Occupation(unittest.TestCase):
    def test_barrier_direct(self):
        for p in range(1,10):
            for q in range(1,9):
                for x in (16,32,128):
                    expected = [0]*(p+1)
                    if (q<<p)>x:
                        for bits in product((0,1),repeat=p-1):
                            k = 1
                            for j,v in enumerate(bits,2):
                                k += v
                                if ((q<<(p-j))+1)*3**k <= x:
                                    break
                            else:
                                expected[k] += 1
                    self.assertEqual(O.profile(q,p,x,[3**i for i in range(p+1)]),expected)

    def test_literal_odd_histories(self):
        for b in (4,6,9):
            mass,rows = O.envelope(b,16)
            for x in range((1<<b)+1,8192,57*2):
                if x%3 == 0:
                    continue
                seen = set()
                while x>=1<<b and x not in seen and len(seen)<90:
                    seen.add(x)
                    x = 3*x+1
                    while x%2 == 0:
                        x //= 2
                for d,w,count,_ in rows:
                    self.assertLessEqual(sum(y<w<<(d-3) for y in seen),count)
                self.assertLessEqual(sum((F(1,v)-F(1,1<<16)
                                           for v in seen if v<1<<16),F()),mass)

    def test_full_integer_bound(self):
        import json
        data = O.report()
        self.assertEqual(data["layers"],1520)
        self.assertEqual(data["total"],F(*json.loads((HERE/"occupation.json").read_text())["total"]))
        self.assertLess(data["total"],F(7,20))
        self.assertLess(data["product_millionths_upper"],1125000)
        self.assertGreater(O.tail(445),O.tail(450))
        self.assertRaises(ValueError,O.tail,451)

    def test_spacing_and_sign(self):
        for k in range(1,5):
            self.assertFalse(any(8*3**k < 9*(1<<a) and 8*(1<<a)<9*3**k
                                 for a in range(12)))
        self.assertTrue(8*3**5 < 9*256 and 8*256 < 9*3**5)
        # Causal reverse potential. No high-floor premise needed for the identity.
        for x in [103,83,(1<<83)-1,(13<<79)-1]:
            d = P.ledger([x])
            r = d["rows"][0]
            a = r["before"]["a"]
            j = r["joint"]
            self.assertEqual(j["Q_power"]*F(2**24,3**15)**a,
                             F(9,8)**15*F(2)**(10*a+r["score"]))
            self.assertEqual(j["rho"],F(j["H"]*x+j["C"],j["H"]*x))

    def test_pressure_on_protected_word(self):
        for n in (1,3,53):
            d = T.protected((1,2)*n,n,padding=6)
            cost = 8+3*n
            self.assertEqual(d["cost"],cost)
            self.assertLess(d["r"],10*(cost+n+1)+2**(cost-2)*3**(n-1))

    def test_nonunit_ablation(self):
        mass, _ = O.envelope(14,52,units=False)
        tighter, _ = O.envelope(14,52)
        self.assertGreater(mass,tighter)
        self.assertGreater(O.envelope(14,52,recursive=False)[0],tighter)


K = module("clock")


class MinimumClocks(unittest.TestCase):
    def test_against_all_compositions(self):
        # Count by forward carry cells, independent of the inverse branch order.
        def words(n,b):
            if n==0:
                yield ()
            else:
                for v in range(1,b-n+2):
                    for w in words(n-1,b-v):
                        yield (v,)+w
        for n in range(1,6):
            bank = {}
            for w in words(n,4*n-2):
                p,h,c,_,_ = P.M.mark(w)
                key = (c*pow(p,-1,h))%h
                value = (sum(w),-c,w)
                bank[key] = min(bank.get(key,value),value)
            self.assertEqual(len(bank),2*3**(n-1))
            for y in range(1,2*3**n,2):
                item = K.candidate(y,n)
                if y%3:
                    self.assertEqual((item["A"],-item["C"],item["word"]),bank[y%3**n])
                else:
                    self.assertIsNone(item)

    def test_boundary_and_high_lifts(self):
        data = K.report()
        self.assertEqual(data["fixed_depth_loser"]["source"],251)
        self.assertEqual(data["wins"],49)
        self.assertEqual(K.decide(251,1,22),(1,()))
        self.assertIsNone(K.decide(2**71-1,3*2**71+3,17))

    def test_low_height_reset_and_exhausted_real_target(self):
        self.assertEqual(K.decide(2**71-1,1,22),(1,()))
        x = 2**95-1
        y = P.M.replay(x,(1,)*94+(2,6,1))
        hit = K.candidate(y,97)
        self.assertLess(hit["source"],x)
        self.assertEqual(P.M.replay(hit["source"],hit["word"]),y)
        self.assertLessEqual(hit["A"],102)


if __name__ == "__main__":
    unittest.main()
