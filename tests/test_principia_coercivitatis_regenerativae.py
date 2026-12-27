import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / "research/2026-12-26/principia_coercivitatis_regenerativae/reserve.py"
spec = importlib.util.spec_from_file_location("press_reserve", path)
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
A, B = ((2,1),), ((3,1),)


class Reserve(unittest.TestCase):
    def test_core_and_strict_slack(self):
        paths = R.core()
        self.assertEqual(set(paths), set(range(1,33)))
        self.assertEqual(max(map(len, paths.values())),112)
        self.assertLess(100**5, 256*33**5)
        for x, row in paths.items():
            self.assertEqual((row[0],row[-1]), (x,1))
            y = x
            while not y % 2:
                y //= 2
            self.assertEqual([v for v in row if v%2][0], y)
            for z in [v for v in row if v%2][1:]:
                y = R.odd_step(y)[0]
                self.assertEqual(z, y)

    def test_telescoping(self):
        for x in range(100003, 102000, 2):
            rows = R.balance(x, 1)
            self.assertEqual(rows[0]["score"],rows[0]["total"])
        self.assertEqual(R.balance(83,7)[-1]["total"],28)

    def test_core_guard(self):
        for z in [0, True, 12, 31, 1]:
            with self.assertRaises(ValueError):
                R.balance(z, 1)

    def test_unbounded_terminal_and_tie(self):
        for n in (4,64,512):
            v = R.PCC.regeneration_family(n, 2)
            self.assertEqual(R.balance(v["source"],1)[0]["score"],10*n-31)
        self.assertEqual(R.PCC.run(141)["chi"],2)
        self.assertEqual(R.PCC.regeneration_family(5,27)["chi"],26)

    def test_above_core_balanced_rank_splice(self):
        t = R.PCC.sew([47,121,91,103,351,83],47)["rows"]
        self.assertEqual(t[-1]["rank_gap"],0)
        self.assertEqual(t[-1]["J"],-35389440)
        self.assertEqual(sum(5*r["run"]["credit"]-r["run"]["before"][0] for r in t),3)
        self.assertTrue(all(min(r["run"]["replay"]["path"])>32 for r in t))

    def test_quotient_control(self):
        t = R.PCC.sew([11,55],11)["rows"]
        self.assertEqual(sum(5*r["run"]["credit"]-r["run"]["before"][0] for r in t),0)
        self.assertEqual([r["J"] for r in R.PCC.sew([1,9],1)["rows"]],[32,0])

    def test_constant_tracks(self):
        for a,m in [(2,2**7*3**4*11),(4,5),(6,7*81),(10,11)]:
            x,_ = R.shadow(a,14,m)
            rows = R.balance(x,14)
            self.assertTrue(all(v["stable"] and v["reset"]==0 for v in rows))
            self.assertEqual(len({v["before"]["t"]%m for v in rows}),1)
            self.assertEqual(len({v["before"]["reserve"] for v in rows}),14)

    def test_fixed_and_contracting(self):
        self.assertIsNone(R.local(1)["copies"])
        self.assertEqual(R.local(141)["copies"],1)
        self.assertEqual(R.local(141)["reserve"],0)
        self.assertLess(3**17, 2**27)
        self.assertGreater(9*17-15*10,0)

    def test_template_bound_and_orientation(self):
        runs = [(A,6),(B,1),(A,1)]
        t = R.triple(229638139,runs)
        self.assertEqual(t["runs"][0]["L"],876)
        self.assertLess(876**25,229638139**9)
        self.assertNotEqual(t["numerator"],0)
        self.assertEqual(t["numerator"],t["modulus"]*t["quotient"])
        self.assertGreater(32*t["M"]**28*t["Q"]**7,t["X"]**2)

    def test_reduced_orientation(self):
        for n in range(1,40):
            runs = [(B, n), (A, n+1), (B, 2*n)]
            x, _ = R.cylinder(runs)
            result = R.alternating(x, n, n+1, 2*n)
            self.assertGreater(result["reduced_high"], 0)
            if result["X"] > 25**5:
                self.assertGreater(result["Q"]**5, result["X"]**2)

    def test_wrong_lift_and_same_pole(self):
        runs = [(A,2),(B,3),(A,4)]
        x,_ = R.cylinder(runs)
        with self.assertRaises(ValueError):
            R.triple(x+2,runs)
        with self.assertRaises(ValueError):
            R.triple(R.cylinder([(A,1)]*3)[0],[(A,1)]*3)
        with self.assertRaises(ValueError):
            R.template(((17,10),))

    def test_binary_loss_and_actual_coefficient(self):
        for x in range(37,1024,2):
            row = R.balance(x,1)[0]
            self.assertEqual(5*row["D"]-row["K"],row["before"]["price"])
            self.assertLessEqual((row["after"]["x"]<<row["A"])*33**row["K"],
                                 x*100**row["K"])


if __name__ == "__main__":
    unittest.main()
