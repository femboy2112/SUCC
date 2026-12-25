import gzip
import importlib.util
from fractions import Fraction as Q
from pathlib import Path
import sys
import unittest
P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_embeddingis_selectivae"
sp=importlib.util.spec_from_file_location("embedding",P/"embedding.py")
E=importlib.util.module_from_spec(sp);sp.loader.exec_module(E)

class SelectedEmbedding(unittest.TestCase):
    def test_odd_lattice_and_prime_marks(self):
        for J in (1,2,9,17,31,56,91):
            L,P,M=E.odd_lattice(J)
            self.assertEqual(L,P*M)
            self.assertEqual(E.gcd(P,M),1)
            self.assertEqual(L%E.oddpart(E.V.upper(J).denominator),0)
            self.assertEqual(E.DG.packet_check(J)["protected_product"],P)

    def test_exact_native_and_shifted_window(self):
        for s,k,j,a,L in ((0,1,20,0,20),(0,1,60,0,60),(3,2,100,7,90),(1,3,80,10,70)):
            x=E.row(s,k,j,a,L); d=x["decode"]
            self.assertEqual(d["status"],"unique")
            self.assertTrue(d["uniform_gap_certified"])
            self.assertEqual(d["selected"],x["audit_selected"])
            self.assertEqual(d["raw_selected"],x["audit_raw"])
            self.assertTrue(x["control_rejected_at"])
            self.assertEqual(len(x["signed_lane_remainders"]),4)

    def test_short_and_early_uncertified(self):
        self.assertEqual(E.row(0,1,12)["decode"]["status"],"uncertified_wrap")
        self.assertEqual(E.row(0,1,60,50,1)["decode"]["status"],"uncertified_lattice")

    def test_synthetic_exhaustive_decoder(self):
        # Standalone finite enumeration, including negative centers and wrapping arcs.
        for M in (3,7,17,37):
            for t in range(M):
                base=Q(3,16);x=(base+Q(t,M))%1
                a,j=2,7
                centers=[((E.B**j-E.B**i)//(E.B-1)*x)%1+Q((-1)**i,10000) for i in range(a,j+1)]
                radii=[Q(1,1000)]*len(centers)
                decoded=E.decode(base,M,centers,radii,a,j)
                candidates=[(base+Q(q,M))%1 for q in range(M)]
                good=[y for y in candidates if all(E.circ((E.B**j-E.B**i)//(E.B-1)*y-c)<=r
                         for i,c,r in zip(range(a,j+1),centers,radii))]
                self.assertEqual(good,[x])
                self.assertEqual(decoded["selected"],x)

    def test_inconsistent_and_boundary(self):
        self.assertEqual(E.decode(Q(),3,[Q(1,2),Q()], [Q(),Q()],0,1)["status"],"inconsistent")
        self.assertEqual(E.decode(Q(),3,[Q(),Q()],[Q(1,68)]*2,0,1)["status"],"uncertified_wrap")
        self.assertEqual(E.decode(Q(),1,[Q(),Q()],[Q(),Q()],0,1)["selected"],0)

    def test_lag_gamma_sewing(self):
        for s,k,j,r,h in ((0,1,60,1,1),(0,1,60,2,1),(3,2,80,3,-2)):
            x=E.lag(s,k,j,r,h)
            self.assertEqual(x["status"],"unique")
            self.assertEqual(len(x["gamma_forces"]),r)
            self.assertEqual(x["mod_lag"],x["raw_lag"]%1)
            self.assertEqual(len(x["signed_source_lag_correction"]),2)

    def test_receipt(self):
        old=sys.modules.get("embedding")
        sys.modules["embedding"]=E
        try:
            sp=importlib.util.spec_from_file_location("es_receipt",P/"probe.py")
            m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
            self.assertEqual(gzip.decompress((P/"receipt.json.gz").read_bytes()),m.payload())
        finally:
            if old is None:sys.modules.pop("embedding",None)
            else:sys.modules["embedding"]=old

if __name__=="__main__":unittest.main()
