"""Run incompatible historical bare-module namespaces in a fresh process."""
from pathlib import Path
import subprocess,sys,unittest

ROOT=Path(__file__).resolve().parents[1]
PACKET=ROOT/"research/2026-12-30/principia_exterioris_solenoidis"

class ExteriorSolenoidRegression(unittest.TestCase):
    def test_exact_packet_isolated(self):
        p=subprocess.run([sys.executable,str(PACKET/"test_exact.py")],
                         cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)

if __name__=="__main__":unittest.main()
