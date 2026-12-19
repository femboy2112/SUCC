import json
from pathlib import Path
import unittest
import probe

class MahlerRadialis(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(json.dumps(probe.receipt(),indent=2)+"\n",
                         Path(__file__).with_name("receipt.json").read_text())

    def test_power_two_order(self):
        from math import gcd,lcm
        for d in range(1,250):
            odd=d//(d&-d)
            for q in range(9):
                Q=2**q
                self.assertGreaterEqual(lcm(d,Q),Q*odd)
                self.assertEqual(lcm(d,Q),d*Q//gcd(d,Q))

if __name__=="__main__":unittest.main()
