import unittest,json,sys
from fractions import Fraction as F
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_vacui_epistemici'
from importlib.util import module_from_spec, spec_from_file_location

# The earlier arithmetic packet still imports its own local vacuum by name.
spec = spec_from_file_location("principia_vacui_epistemici", base / "vacuum.py")
ve = module_from_spec(spec)
sys.modules[spec.name] = ve
spec.loader.exec_module(ve)

class VacuumTests(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(json.loads(json.dumps(ve.run(),default=str)),json.loads((base/'receipt.json').read_text()))
    def test_atomic_closure(self):
        bank={-1:F(1,3),1:F(1,3),3:F(1,3)}
        r=ve.posterior(bank,-1,3)
        self.assertEqual(r['remaining'],1)
        self.assertEqual(r['rows'][-1]['posterior_atom'],'1')
        self.assertEqual(r['word'],(1,1,1))
    def test_stopping(self):
        r=ve.stopping(8,4)
        self.assertLessEqual(F(r['risk']),F(1,4))
        self.assertEqual(F(r['risk']),F(r['direct_count'],256))
    def test_hidden_deck(self):
        z=ve.local_ports((1,2),3,2)
        self.assertEqual(z['joint_views'],72)
        w=(1,2);q=-3;blind=(1,2,3)
        pub=ve.public(w,q,blind);wit=(q%ve.ELL,)+blind
        a=ve.prove(w,wit,(3,2,1,0),1);b=ve.prove(w,wit,(3,2,1,0),2)
        self.assertEqual(ve.extract(w,pub,a,b),wit)
        self.assertTrue(ve.verify(w,pub,ve.simulate(w,pub,4,(2,3,4,5))))
    def test_predictive_vacuum_not_ground(self):
        r=ve.innovation(-1,6,-1,'1')
        self.assertEqual(r['states'],[-1]*7)
        self.assertTrue(all(F(z)==0 for z in r['force']))

if __name__=='__main__':unittest.main()
