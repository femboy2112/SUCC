"""Finite controls for CT; the analytic theorems are in the research manuscript."""
from pathlib import Path
import unittest
from fractions import Fraction as Q
import copy
import importlib.util
import json
import sys

P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_consensus_tomographiae"

def load(name):
    spec=importlib.util.spec_from_file_location("ct_"+name,P/(name+".py"))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

A=load("agreement")
T=load("tomography")
S=T.S

class TestConsensusTomographiae(unittest.TestCase):
    def test_native_source(self):
        for j in range(1,51):
            self.assertEqual(A.pole(j),A.positive_pole(j))
            self.assertGreater(A.pole(j),A.pole(j+1))
        for n in (0,1,9,47):
            row=A.record(n,4,4)
            self.assertTrue(A.verify_record(row))
            self.assertEqual(row["word"],A.record(n,4,12)["word"])
            bad=copy.deepcopy(row);bad["omitted_upper"]=["0","1"]
            self.assertFalse(A.verify_record(bad))
        self.assertEqual(A.record(0,4)["word"],0x3243)

    def test_bitcoin_header(self):
        raw=bytes.fromhex(A.bitcoin_genesis())
        self.assertEqual(len(raw),80)
        self.assertEqual(A.chainwork(0x1d00ffff),4295032833)
        for b in (0,0x1d80ffff,0x2300ffff):
            with self.assertRaises(ValueError):A.compact(b)

    def test_semantic_chain_mutations(self):
        rows=[A.record(n,3,6) for n in range(3)]
        b=A.make_block(rows)
        self.assertTrue(A.verify_chain([b],0,3))
        bad=copy.deepcopy(rows);bad[1]["word"]^=1
        bad2=copy.deepcopy(rows);bad2[1]["deck"]="0"
        for payload in (bad,bad2,[rows[0],rows[2]]):
            f=A.make_block(payload)
            self.assertTrue(A.verify_chain([f],0,3,semantic=False))
            self.assertFalse(A.verify_chain([f],0,3))
        b["header"]="00"
        self.assertFalse(A.verify_chain([b],0,3))

    def test_merkle_position_count(self):
        rows=[A.record(n,3,6) for n in range(3)]
        p=A.opening(rows,2)
        self.assertTrue(A.verify_opening(rows[2],2,3,p,A.root(rows)))
        self.assertFalse(A.verify_opening(rows[2],2,4,p,A.root(rows)))
        self.assertFalse(A.verify_opening(rows[2],1,3,p,A.root(rows)))
        self.assertFalse(A.verify_opening(rows[2],1,2**64,p,A.root(rows)))

    def test_observer_fiber_and_semantic_equality(self):
        a=A.record(0,4,6);b=A.record(0,4,12)
        self.assertEqual(a["word"],b["word"])
        self.assertNotEqual(A.root([a]),A.root([b]))
        self.assertTrue(A.verify_record(a) and A.verify_record(b))
        self.assertNotEqual(a["word"],A.record(4,4,6)["word"])
        self.assertEqual(A.budget(list(range(16)),[i%4 for i in range(16)]),(Q(1,4),Q(1,4),4))

    def test_debt_factorial_controls(self):
        self.assertEqual(A.debt(list(range(16))*2,[0]*16+[1]*16,16),(0,0,0))
        self.assertEqual(A.debt(list(range(16)),list(range(16)),16),(0,Q(15,16),Q(15,16)))
        self.assertEqual(A.debt([7]*16,[i%4 for i in range(16)],16),(Q(15,16),0,Q(15,16)))
        self.assertEqual(A.debt([0,0,0,1],[0,0,1,1],2),(Q(1,8),Q(1,8),Q(1,4)))
        with self.assertRaises(ValueError):A.debt([0],[0,1],4)

    def test_signed_kernel_and_refinement(self):
        for m in (1,3,7):
            self.assertEqual(A.kernel(Q(),m),(1-Q(1,m*m))/6)
            self.assertEqual(A.kernel(Q(2,9),m),A.kernel(-Q(2,9),m))
        lags=[(A.record(n,2,5),A.record(n+4,2,5)) for n in (8,13,29)]
        tight=[(A.record(n,2,12),A.record(n+4,2,12)) for n in (8,13,29)]
        lo,hi=A.chart_interval(lags,3);l2,h2=A.chart_interval(tight,3)
        self.assertLessEqual(max(lo,l2),min(hi,h2))
        self.assertLess(h2-l2,hi-lo)

    def test_exact_weighted_jet_and_prony(self):
        nodes=[-2*S.I,0,3*S.I]
        weights=[S.I/3,S.Rational(1,3),1-S.I/4]
        for k,g in ((1,1),(7,3)):
            self.assertEqual(T.rate_moment(k,g,0),1)
            jets=T.jet_coeffs(k,g,nodes,weights,8)
            q=T.weighted_moments(k,g,jets)
            self.assertEqual(T.prony(q,3),dict(zip(nodes,weights)))
            q[-1]+=1
            with self.assertRaises(ValueError):T.prony(q,3)
        with self.assertRaises(ValueError):T.prony([1,1,1,1],2)

    def test_numerical_alias_holdout(self):
        import mpmath as mp
        with mp.workdps(75):
            f,p,q,err=T.numeric_finite_alias(16,3,(17,103),mp)
            self.assertLess(max(err),mp.mpf("1e-50"))
            self.assertTrue(all(a*b==0 for a,b in zip(p,q)))
            self.assertGreater(abs(sum((a-b)*T.response(503,16,3,w,mp)
                                       for a,b,w in zip(p,q,f))),mp.mpf("1e-5"))

    def test_published_receipt(self):
        r=json.loads((P/"receipt.json").read_text())
        self.assertTrue(A.verify_chain(r["chain"],0,4))
        for b in r["false_work_controls"].values():
            self.assertTrue(A.verify_chain([b],0,4,semantic=False))
            self.assertFalse(A.verify_chain([b],0,4))
        for row in r["fresh_holdout"]:self.assertTrue(A.verify_record(row))
        self.assertEqual(list(map(str,A.debt([row["word"] for row in r["source_rows"]],
            [row["n"]%4 for row in r["source_rows"]],16**4))),r["square_debt"])

if __name__=="__main__":unittest.main()
