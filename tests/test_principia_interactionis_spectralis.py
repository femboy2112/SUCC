import sys,unittest
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_interactionis_spectralis"))
import interaction as I

class Interaction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a=I.source_chart(17,3);cls.r=I.receiver(cls.a,4)
        cls.g=I.actual_graph(16,11,1)

    def test_exact_source_divided_difference_and_anchor(self):
        for J,t in ((0,2),(17,3),(43,4),(97,2)):
            a=I.source_chart(J,t)
            self.assertEqual(I.source_values(a,a["coefficients"]),a["history"]["v"])
            self.assertEqual(len(a["marks"]),4*(t+1))
            self.assertEqual([b-a for a,b in zip(a["history"]["v"],I.source_values(a,a["coefficients"],a["seed"]+F(1,7)))],
                             [F(16**i,7) for i in range(t+1)])

    def test_native_covariance_and_offdiagonal(self):
        p=self.r["row"]["p"];C=self.r["C"]
        self.assertEqual(I.rank(C),len(p)-1)
        self.assertEqual(I.mv(C,[1]*len(p)),[0]*len(p))
        for j in range(len(p)):
            e=I.eye(len(p))[j]
            self.assertEqual(I.mv(C,e),I.A.susceptibility(p,e))
        self.assertTrue(all(C[i][j]<0 for i in range(len(p)) for j in range(i)))
        self.assertNotEqual(self.r["H"],self.r["logZ_hessian"])

    def test_lane_alias_and_rank(self):
        a,r=self.a,self.r;d=a["denominators"]
        v=[F(d[0]),F(-d[1])]+[F()]*(len(d)-2)
        self.assertEqual(I.mv(a["force"],v),[0]*a["t"])
        self.assertEqual(I.mv(r["H"],v),[0]*len(d))
        self.assertNotEqual(v,[0]*len(d))
        self.assertEqual(I.rank(r["H"]),a["t"])
        self.assertNotEqual(I.E.moments(list(zip(d,v)),3),(0,0,0))

    def test_exact_nonlinear_secants_fresh(self):
        for J,t,s in ((0,2,3),(43,4,2),(101,3,5)):
            a=I.source_chart(J,t);r=I.receiver(a,s)
            z=[F((-1)**i,i+1) for i in range(len(a["labels"]))]
            eps=min(c["margin"]/abs(I.dot(c["difference"],z)) for c in r["chamber"] if I.dot(c["difference"],z))/4
            for e in (eps,-eps):
                y=I.exact_step(a,r,z,e)
                self.assertNotEqual(y["p"],r["row"]["p"])
            with self.assertRaises(ValueError):I.exact_step(a,r,z,16*eps)

    def test_positivity_edge_covariance(self):
        H=self.r["H"];p=self.r["row"]["p"];v=[F(i-3,7) for i in range(len(H))]
        actual=I.dot(v,I.mv(H,v));u=I.mv(self.r["L"],v)
        self.assertEqual(actual,I.A.cross(p,u,u))
        self.assertGreater(actual,0)
        self.assertLess(I.A.cross(p,u,[-a for a in u]),0)

    def test_gamma_log_and_congruence(self):
        for s in (F(-3,2),F(1,2),F(3)):
            T=I.gamma_matrix(s,I.Q,6)
            self.assertEqual(T,I.exponential_nilpotent(I.gamma_log(I.Q,6),s))
            self.assertEqual(I.mm(T,I.gamma_matrix(-s,I.Q,6)),I.eye(6))
        H=self.r["H"];T=I.lane_gamma(F(3,2),I.Q,self.a["labels"]);U=I.lane_gamma(F(-3,2),I.Q,self.a["labels"])
        self.assertEqual(I.mm(T,U),I.eye(len(H)))
        self.assertEqual(I.congruence(I.congruence(H,U),T),H)
        self.assertNotEqual(I.congruence(H,U),H)

    def test_common_history_not_tensor_product(self):
        H=[[F(i==j==0) for j in range(4)] for i in range(4)]
        same=I.lag_gamma(2,I.Q,H,"common")
        independent=I.lag_gamma(2,I.Q,I.lag_gamma(2,I.Q,H,"left"),"right")
        self.assertNotEqual(same,independent)
        self.assertEqual(same[1][1],2*I.Q)
        self.assertEqual(independent[1][1],4*I.Q**2)
        self.assertEqual(I.lag_gamma(-2,I.Q,same,"common"),H)
        self.assertEqual(I.lag_gamma(-2,I.Q,I.lag_gamma(-2,I.Q,independent,"right"),"left"),H)

    def test_tensor_mixed_jet_complete(self):
        d=self.a["denominators"];H=self.r["H"]
        for first in (0,1):
            M=I.moments(d,H,first)
            self.assertEqual(I.recover(d,M,first),H)
        self.assertEqual(I.mixed_jet(d,H,1,2),I.E.gauss_scale((0,1),8*I.moments(d,H,1)[0][1]))
        self.assertEqual(I.cayley_pair(d,H,0,F(1,7)),(0,0))
        self.assertEqual(I.cayley_pair(d,H,F(1,7),F(1,7))[1],0)
        with self.assertRaises(ValueError):I.recover([1,1],[[1,0],[0,1]])

    def test_diagonal_and_single_axis_alias(self):
        d=[1,4,5]
        H=[[F(0),F(3),F(-4)],[F(3),F(0),F(1)],[F(-4),F(1),F(0)]]
        # (z+5)*3 - (z+4)*4 + (z+1)*1 = 0
        for x in (0,3,7,11):
            self.assertEqual(I.resolvent(d,H,x,x),0)
        self.assertNotEqual(I.resolvent(d,H,2,7),0)
        self.assertEqual(I.recover(d,I.moments(d,H)),H)

    def test_projected_commutator_bands(self):
        d=self.a["denominators"];H=self.r["H"]
        for k,M in I.bands(d,H):
            self.assertEqual(I.comm(d,M),I.scale(M,k))
        self.assertEqual(I.rank(I.comm(d,H))%2,0)
        self.assertNotEqual(I.comm(d,H),I.scale(H,0))

    def test_actual_talisman_graph_and_lock(self):
        a=self.g;g=a["graph"]
        self.assertTrue(g["positive_definite"])
        gap=I.rational_gap(g)["lower"]
        self.assertGreater(gap,0)
        self.assertLessEqual(gap*sum(x*x+y*y for x,y in a["amplitudes"]),a["matrix_interval"][0])
        self.assertGreater(len(I.graph_moment_channels(g)),1)
        self.assertTrue(I.IO.overlaps(a["matrix_interval"],a["edge_interval"]))
        self.assertGreater(a["matrix_interval"][0],0)
        locked=[dict(v,P=v["mid"],Q=v["mid"],delta=F()) for v in g["vertices"]]
        self.assertFalse(I.phase_graph(locked,1)["positive_definite"])
        self.assertEqual(I.rational_gap(I.phase_graph(locked,1))["lower"],0)
        shifted=[dict(v,P=v["P"]+F(16**v["n"],7),Q=v["Q"]+F(16**v["n"],7),mid=v["mid"]+F(16**v["n"],7)) for v in g["vertices"]]
        self.assertEqual(I.phase_graph(shifted,1)["M"],g["M"])
        self.assertNotEqual(shifted,g["vertices"])

    def test_log_gamma_path_expansion(self):
        v=self.g["twin"]["vertices"]
        for affine in (False,True):
            r=I.common_path_emission(v,11,4,-3,F(3,2),affine,F(1,7))
            self.assertEqual(sum(w for _,w in r["emission"]),r["coefficient"])
            self.assertGreater(len(r["paths"]),len(r["emission"]))
        self.assertNotEqual(I.common_path_emission(v,11,3,2,2,False)["emission"],
                            I.common_path_emission(v,11,3,2,2,True)["emission"])

    def test_realification_and_cayley(self):
        H=[[F(2),F(-1)],[F(-1),F(3)]];J=I.Jmatrix(2);L=I.paired_receiver(H)
        self.assertEqual(I.mm(J,L),I.mm(L,J))
        U=I.cayley(H,F(3,7))
        self.assertEqual(I.mm(I.tr(U),U),I.eye(4))
        self.assertEqual(I.congruence(L,U),L)
        self.assertNotEqual(U,I.eye(4))

    def test_actual_selected_cross_receiver(self):
        for params in ((160,1,2,80,2,-1),(320,0,1,150,1,1)):
            z=I.selected_receiver(params,3);n=len(z["records"])
            self.assertGreaterEqual(n,2)
            for j,a in enumerate(z["records"]):
                o=a["ordinary"]
                self.assertEqual(len(o["terms"]),(j+1)**2)
                I.A.D.intersect(o["interval"],o["parent_interval"])
                self.assertGreater(o["p"][0],0)

if __name__=="__main__":unittest.main()
