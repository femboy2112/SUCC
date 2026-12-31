"""Isolate historical bare-module names from unrelated discovery suites."""
from pathlib import Path
import subprocess,sys,unittest,os
ROOT=Path(__file__).resolve().parents[1]
PACKET=ROOT/"research/2026-12-30/principia_radiationis_causalis"

class CausalRadiationRegression(unittest.TestCase):
    def test_isolated_packet(self):
        env=dict(os.environ);env["PYTHONPATH"]=str(ROOT)
        p=subprocess.run([sys.executable,str(PACKET/"test_exact.py")],cwd=ROOT,env=env,capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)
if __name__=="__main__":unittest.main()
