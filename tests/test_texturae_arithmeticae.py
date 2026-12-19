"""TEX arithmetic geometry: standalone exact certificates and finite controls."""
import importlib.util
from pathlib import Path
import unittest

root = Path(__file__).resolve().parents[1] / "research" / "2026-12-17" / "principia_texturae_arithmeticae"

def load(name):
    spec = importlib.util.spec_from_file_location("texturae_"+name, root/(name+".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

probe, cert = load("probe"), load("certificate")

class TexturaeTests(unittest.TestCase):
    def test_metric_and_native_prime_covariance(self):
        self.assertEqual(probe.geometry(), 256)
        self.assertEqual(probe.authentic_prime_factors(), 135)

    def test_marked_sewing(self):
        self.assertEqual(probe.sew_exact()["triple_reassociations"], 189)
        self.assertEqual(probe.frobenius()["closed_genus_checks"], 45)

    def test_completed_center_and_finite_negative(self):
        r = cert.certificate(1024)
        self.assertTrue(r["strict_positive_curvature"])
        self.assertTrue(r["finite_negative_control"]["strict_negative_curvature"])

    def test_refined_interval(self):
        r = cert.certificate(4096)
        self.assertTrue(r["strict_positive_curvature"])
        self.assertGreater(cert.F(r["gaussian_curvature"][0]), cert.F(3,10))

if __name__ == "__main__":
    unittest.main()
