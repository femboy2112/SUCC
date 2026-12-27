import sys,unittest
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_rigiditatis_spectralis"))
import rigidity as R
I=R.I

class Rigidity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b=R.bridge(17,4,-3,5)
        cls.a=cls.b["chart"];cls.p=cls.b["receiver"];cls.q=cls.b["quotient"]
        cls.x=[F((-1)**i,i+1) for i in range(len(cls.a["labels"]))]

    def test_three_plus_one_kernel_and_orthogonality(self):
        a=self.a;t=a["t"];d=a["denominators"];basis=[]
        for j in range(t+1):
            for k in range(3):
                z=R.zeros(len(d));z[4*j+k]=d[4*j+k];z[4*j+3]=-d[4*j+3]
                basis.append(z)
        basis.append([F(d0,4) for d0 in d])
        self.assertEqual(I.rank(basis),3*(t+1)+1)
        for z in basis:
            self.assertEqual(I.mv(self.p["H"],z),R.zeros(len(d)))
        p=R.split(a,self.x)
        self.assertEqual(R.join(a,p["g"],p["origin"],p["local"]),self.x)
        m=R.quotient_section(a,p["g"]);s=R.split(a,m)
        self.assertEqual(s["mean"],0);self.assertEqual(s["local"],[R.zeros(3)]*(t+1))
        self.assertEqual(R.norm2(s["normalized"]),p["quotient_norm2"])
        self.assertEqual(R.norm2(p["normalized"]),p["hidden_norm2"]+p["quotient_norm2"])

    def test_integral_chart_and_walsh_carry(self):
        a=self.a;x=a["coefficients"];t=R.integral_tape(a,x)
        self.assertEqual(R.integral_join(a,t),x)
        self.assertEqual(sum([R.walsh_integral_inverse(w) for w in t["walsh"]],[]),t["normalized_integer"])
        self.assertEqual(I.mm(R.W,I.tr(R.W)),I.scale(I.eye(4),4))
        with self.assertRaises(ValueError):R.walsh_integral_inverse([1,0,0,0])
        with self.assertRaises(ValueError):R.join(a,[0]*a["t"],0,[])

    def test_quotient_inverse_exact(self):
        b=self.b;H=self.q["Hv"];V=b["chart"]["V"][1:]
        self.assertEqual(I.mm(H,self.q["Hvi"]),I.eye(len(H)))
        self.assertEqual(I.congruence(H,V),self.p["H"])
        v=I.mv(V,self.x);dp=I.mv(self.p["dP"],self.x)
        self.assertEqual(R.invert_tangent(self.q,dp),v)
        bad=dp[:];bad[0]+=1;bad[-1]-=1
        with self.assertRaises(ValueError):R.invert_tangent(self.q,bad)

    def test_finite_odds_inverse_same_cell(self):
        a,p=self.a,self.p;x=self.x
        eps=min(c["margin"]/abs(I.dot(c["difference"],x)) for c in p["chamber"] if I.dot(c["difference"],x))/5
        for e in (eps,-eps):
            new=I.exact_step(a,p,x,e)
            self.assertEqual(R.invert_row(a,p,new),[e*v for v in I.mv(a["V"][1:],x)])
        self.assertEqual(R.invert_row(a,p,p["row"]),R.zeros(a["t"]))

    def test_true_primary_derivative_extra_clock(self):
        for J,t,h,s in ((1,1,1,1),(3,2,1,3),(17,4,-3,5),(43,3,2,2)):
            b=R.bridge(J,t,h,s);v=b["vertices"];a=b["chart"]
            self.assertEqual([(y["P"]-x["P"])/(R.B-1) for x,y in zip(v,v[1:])],a["history"]["v"])
            self.assertEqual([sum(x["force"] for x in r) for r in b["q_lane_marks"]],
                             [y["Q"]-R.B*x["Q"] for x,y in zip(v,v[1:])])
            self.assertEqual(len(v),t+2);self.assertTrue(R.verify_null_bounds(v))

    def test_final_adjacent_pole_is_essential(self):
        a=self.a;t=a["t"];v=R.zeros(t);v[-1]=F(1)
        z=I.mv(self.q["maps"]["Z"],v)
        self.assertEqual(z[:-1],R.zeros(t+1))
        self.assertEqual(z[-1],1)
        x=R.quotient_section(a,I.mv(self.q["maps"]["Fv"],v))
        w=R.bridge_variation(a,x)
        self.assertEqual(w["amplitude"],z)

    def test_primary_constant_gauge_and_lane_null(self):
        a=self.a;d=a["denominators"]
        base=R.bridge_variation(a,self.x)
        shift=[x+F(v,4) for x,v in zip(self.x,d)]
        w=R.bridge_variation(a,shift)
        self.assertEqual(w["v"],base["v"]);self.assertEqual(w["amplitude"],base["amplitude"])
        self.assertEqual(w["primary_anchor"]-base["primary_anchor"],-F(1,15))
        self.assertNotEqual(w["primary"],base["primary"])

    def test_shared_tap_complement_probe(self):
        # Opposite signed shared offset-4 tap, Q-only taps fixed as a declared
        # intervention. Invisible primary move changes Q's comparison force.
        a=self.a;d=a["denominators"];x=R.zeros(len(d))
        x[0]=-F(d[0],7);x[1]=F(d[1],7)
        self.assertEqual(I.mv(a["force"],x),R.zeros(a["t"]))
        self.assertEqual(R.bridge_variation(a,x)["amplitude"],R.zeros(a["t"]+2))
        v=self.b["vertices"];mut=[dict(r) for r in v]
        for j,r in enumerate(mut[1:],1):
            r["Q"]-=F(16**(j-1),7);r["delta"]=r["P"]-r["Q"];r["mid"]=(r["P"]+r["Q"])/2
        g=I.phase_graph(mut,self.b["graph"]["h"]);orig=self.b["graph"]
        self.assertNotEqual(g["M"],orig["M"])
        self.assertNotEqual(g["edges"][0]["holonomy"]%1,orig["edges"][0]["holonomy"]%1)

    def test_gamma_boundary_carry_normalized(self):
        a=self.a;d=a["denominators"];c=[F(x,4) for x in d]
        self.assertEqual(R.split(a,c)["g"],R.zeros(a["t"]))
        v=R.normalized_gamma(a,c,F(3,2))
        self.assertEqual(v["g"],v["boundary"])
        self.assertNotEqual(v["g"],R.zeros(a["t"]))
        self.assertEqual(R.normalized_gamma(a,v["output"],F(-3,2))["output"],c)
        for s in (F(1,2),F(-3,2),F(3)):
            q=R.normalized_gamma(a,self.x,s)
            self.assertEqual(R.normalized_gamma(a,q["output"],-s)["output"],self.x)

    def test_raw_gamma_contrast_reactivation(self):
        a=self.a;d=a["denominators"];x=R.zeros(len(d));x[0]=d[0];x[1]=-d[1]
        self.assertEqual(R.split(a,x)["g"],R.zeros(a["t"]))
        self.assertEqual(R.normalized_gamma(a,x,1)["g"],R.zeros(a["t"]))
        v=R.raw_gamma(a,x,1)
        self.assertNotEqual(v["g"],R.zeros(a["t"]))
        self.assertEqual(R.raw_gamma(a,v["output"],-1)["output"],x)
        w=R.raw_gamma(a,self.x,F(3,2))
        self.assertEqual(R.raw_gamma(a,w["output"],F(-3,2))["output"],self.x)

    def test_quotient_gamma_intertwiner(self):
        t=self.a["t"]
        for s in (F(-3,2),F(1,2),F(3)):
            g=R.quotient_transport(t,s)
            self.assertEqual(I.mm(g["maps"]["Z"],g["G"]),I.mm(g["integrated"],g["maps"]["Z"]))
            H=self.q["Hv"];self.assertEqual(I.congruence(I.congruence(H,g["inverse"]),g["G"]),H)

    def test_uniform_coercivity_and_exact_graph_channels(self):
        for J,t,h,s in ((3,2,1,3),(17,4,-3,5),(43,3,2,2),(67,5,-4,7)):
            b=R.bridge(J,t,h,s);a=b["chart"];v=[F((-1)**i,i+2) for i in range(t)]
            x=R.quotient_section(a,I.mv(b["quotient"]["maps"]["Fv"],v));z=R.coupled_probe(b,x)
            lo,hi=z["coupled_interval"];const=z["constant"]
            self.assertGreater(lo,0)
            self.assertGreaterEqual(hi,const["coupled_lower"]*z["norm2"])
            self.assertLessEqual(lo,const["coupled_upper"]*z["norm2"])
            self.assertGreater(len(R.pullback_channels(b)),1)
            self.assertTrue(I.IO.overlaps(z["coupled_interval"],R.coupled_channel_box(R.coupled_channels(b),v)))

    def test_flat_graph_still_rigid_on_anchored_quotient(self):
        z=R.bridge_variation(self.a,self.x);v=z["v"][1:];x=z["amplitude"]
        self.assertGreaterEqual(R.kinetic(x),2*R.Q*R.norm2(v))
        # No holonomy needed on the anchored integrated image.
        orig=self.b["vertices"];same=[dict(r,P=r["mid"],Q=r["mid"],delta=F()) for r in orig]
        g=I.phase_graph(same,1)
        self.assertFalse(g["positive_definite"])
        lo,hi=I.graph_box(g,[(y,F()) for y in x])
        self.assertLessEqual(lo,R.kinetic(x));self.assertGreaterEqual(hi,R.kinetic(x))

    def test_Fisher_only_degenerates_with_age(self):
        for t in (2,5,9):
            a=I.source_chart(17,t);r=I.receiver(a,1);q=R.quotient_receiver(a,r)
            v=[F(1)]+R.zeros(t-1)
            f=R.energy(q["Hv"],v)
            self.assertLessEqual(f,R.DMAX**2*R.KMAX/R.KMIN*(1-R.Q)*R.Q**(t-1))
            self.assertGreater(f,0)

    def test_age_quotient_norm_not_uniform(self):
        for t in (2,5,10):
            a=I.source_chart(17,t);v=[F(1)]*t;g=I.mv(R.visible_maps(t)["Fv"],v)
            x=R.quotient_section(a,g);z=R.split(a,x)
            self.assertGreaterEqual(z["quotient_norm2"],F(225**2*t*(t*t-1),48))
            self.assertEqual(z["mean"],0)
            self.assertEqual(R.norm2(I.mv(a["V"][1:],x)),t)

    def test_kernel_constants_and_aperture(self):
        for k in range(16):
            a=I.A.compatibility(F(k,16));b=I.A.compatibility(F(k+1,16))
            self.assertTrue(R.KMIN<=a<=R.KMAX)
            self.assertEqual((b-a)*16,F(2*k+1,16)-1)
        self.assertEqual(I.A.compatibility(F(1,2)),R.KMIN)
        self.assertEqual(I.A.compatibility(0),R.KMAX)
        with self.assertRaises(ValueError):R.bounds(1,100)
        for h in (1,2,7,51):
            self.assertGreater(R.bounds(h,h)["cos_lower"],F(7,8))

if __name__=="__main__":unittest.main()
