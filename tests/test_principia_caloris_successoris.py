import json,gzip,hashlib,unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
ROOT=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_caloris_successoris"
spec=spec_from_file_location("cs_probe",ROOT/"probe.py");P=module_from_spec(spec);spec.loader.exec_module(P)

class Carry(unittest.TestCase):
    def test_successor(self):
        for m in range(1,400):
            s=P.successor(m);self.assertEqual(P.ratio(s["S"]),F(m+1,m))
    def test_mutated_carry(self):
        s=P.successor(43);h,f=s["S"]
        self.assertNotEqual(P.ratio((h+1,f)),F(44,43))
    def test_collatz(self):
        for n in range(1,400,2):P.collatz(n)
    def test_unbounded_raw_turnover(self):
        for r in range(2,9):
            s=P.successor(3**r);self.assertGreaterEqual(sum(abs(e) for p,e in s["raw"]),r+1)
    def test_hot_root(self):
        for t,H in enumerate((1,2,5,12)):
            k=2*3**t;r=P.collatz((2**k-1)//3);self.assertEqual((r["y"],r["a"],r["successor"]["S"][0]),(1,k,H))
    def test_ancestry_overlap(self):
        before=P.TG.addr(7);after=P.TG.addr(9)
        self.assertNotEqual(before,after)
        self.assertTrue(set(dict(before[1]))&set(dict(after[1])))

class RotorAndHeat(unittest.TestCase):
    def test_rotor_deck(self):
        self.assertEqual(P.rotor(12,11,12)[-1],str(F(23,11)))
        self.assertNotEqual(P.rotor(12,11,1)[-1],P.rotor(12,23,1)[-1])
    def test_congruence_thresholds(self):
        self.assertEqual(P.threshold_count(5,3,[0,5],[2,2]),0)
        self.assertEqual(P.threshold_count(5,3,[0,5],[1,2]),5)
    def test_p2_support(self):
        d=P.distribution(2,3,[0,-1])
        self.assertEqual(d[(0,0)],0);self.assertEqual(sum(d.values()),8)
    def test_prime_consecutive(self):
        d=P.distribution(7,2,[0,-1]);self.assertEqual(d[(0,0)],35);self.assertEqual(d[(0,2)],1)
    def test_repeated_center(self):
        d=P.distribution(5,3,[0,0]);h=P.heat(5,3,d,[0,0])
        self.assertEqual(h["conditional"],[]);self.assertEqual(h["nearest_depth"],3)
    def test_nearest_prefix(self):
        c=[0,5,25];d=P.distribution(5,3,c);h=P.heat(5,3,d,c)
        self.assertEqual((h["nearest_depth"],h["siblings"]),(2,1))
    def test_past_only_collision(self):
        c=[0,5,1];d=P.distribution(5,2,c);h=P.heat(5,2,d,c)
        self.assertEqual((h["nearest_depth"],h["siblings"]),(0,1))
        self.assertEqual(h,P.heat(5,2,P.distribution(5,2,[0,1]),[0,1]))
    def test_sibling_count(self):
        c=[0,5,10,15,20];h=P.heat(5,2,P.distribution(5,2,c),c)
        self.assertEqual((h["nearest_depth"],h["siblings"]),(1,4));self.assertEqual(h["conditional"],[])
    def test_mixed_crt(self):
        P.crt_cert([(2,2),(3,2),(5,1)],[0,2,6])
    def test_sync(self):
        r=P.synchronize([(2,3),(5,2)])
        self.assertEqual((r["N"],len(r["rows"])),(25,200))
    def test_period_carry(self):
        P.period_control(72,73,12)
    def test_entropy_mutation(self):
        c=[0,5,25];d=P.distribution(5,3,c)
        with self.assertRaises(AssertionError):P.heat(5,3,d,[0,1,2])
    def test_depth_no_p2_heat(self):
        c=[0,1];self.assertEqual(P.heat(2,1,P.distribution(2,1,c),c)["conditional"],[])
        self.assertNotEqual(P.heat(2,3,P.distribution(2,3,c),c)["conditional"],[])

class LegalWords(unittest.TestCase):
    def test_lift(self):
        for w in product((1,2,3),repeat=3):
            n,q,_=P.word_lift(w)
            for k in (1,7):P.replay(n+q*k,w)
    def test_bad_word(self):
        with self.assertRaises(ValueError):P.word_lift((1,0))
        with self.assertRaises(AssertionError):P.replay(7,(2,))
    def test_word_coupling(self):
        for w in ((1,2,3),(2,2,2,2),(5,7,2,3)):
            for p in (5,7,11):P.word_cert(w,p,2)
    def test_word_crt(self):
        P.crt_cert([(5,2),(7,1)],[],(1,2,3))
    def test_target_discriminant(self):
        for p in (5,7,11,13):
            r=P.word_cert((1,1,1,2),p,2)
            self.assertEqual(r["heat"]["nearest_depth"]>0,r["target_discriminant"]%p==0)
    def test_tail_bound(self):
        P.tail_control((5,1,7,2),13)

class RootResonance(unittest.TestCase):
    def test_root_carry(self):
        r=P.resonance();self.assertEqual(r["carry"],(0,()));self.assertEqual(r["cycle"],[1,4,2,1])
    def test_root_unique_small(self):
        for n in range(3,600,2):self.assertNotEqual(P.TG.T(n)[0],n)
    def test_false_lock(self):
        for h in (1,3,8):
            r=P.root_shadow(100,h,105)
            self.assertTrue(all(n>1 and n%(2**h*105)==1 for n in r["orbit"]))
            if h==1:self.assertEqual(r["next_a"],1)
    def test_receipt(self):
        manifest=json.loads((ROOT/"RECEIPT_MANIFEST.json").read_text());b=b""
        for r in manifest["parts"]:
            x=(ROOT/r["file"]).read_bytes();self.assertEqual(hashlib.sha256(x).hexdigest(),r["sha256"]);b+=x
        self.assertEqual(hashlib.sha256(b).hexdigest(),manifest["sha256"])
        data=json.loads(gzip.decompress(b));self.assertEqual(len(data["successors"]),3000)
        self.assertEqual(len(data["word_tables"]),336)
        self.assertEqual(len(data["resonance"]["shadows"]),36)
