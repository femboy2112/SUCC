import unittest, sys, random
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
from fractions import Fraction as F
from itertools import product
from math import gcd
src=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_ratificationis_retrospectivae/retrospective.py"
sp=spec_from_file_location("ratification",src);r=module_from_spec(sp);sys.modules[sp.name]=r;sp.loader.exec_module(r)

def literal(m,n):
    out=[m];labels=[]
    for _ in range(n):
        x=6*m+4;a=0
        while x%2==0:x//=2;a+=1
        m=(x-1)//2;out.append(m);labels.append(a)
    return out,tuple(labels)

def diff(xs,k):
    for _ in range(k):xs=[b-a for a,b in zip(xs,xs[1:])]
    return xs

class Retrospective(unittest.TestCase):
    def test_all_jet_coefficients(self):
        for n in range(5):
            for w in product(range(1,5),repeat=n):
                c=r.chart(w);p=c["word"]
                for q in (0,3,2**80+7):
                    xs,labels=literal(p.source(q),n)
                    self.assertEqual(labels,w)
                    self.assertEqual(xs,[b*q+d for b,d in zip(c["slopes"],c["offsets"])])
                    for k in range(n+1):
                        for i,j in enumerate(diff(xs,k)):
                            a,b=r.jet_chart(c,i,k)
                            self.assertEqual(a*q+b,j)
                beta,_=r.jet_chart(c,0,n)
                self.assertEqual(gcd(beta,6),1)
        for a in range(1,8):
            for n in range(1,9):
                c=r.chart((a,)*n)
                self.assertEqual(r.jet_chart(c,0,n)[0],(3-2**a)**n)

    def test_effective_apertures_and_joint_fibers(self):
        rng=random.Random(7343)
        for _ in range(500):
            c=r.chart(tuple(rng.randint(1,4) for _ in range(rng.randrange(5))))
            w=c["word"];Q=rng.randrange(30);B=w.source(Q)+rng.randrange(w.P)
            reports=[]
            for _ in range(3):
                i=rng.randrange(w.n+1);k=rng.randrange(w.n-i+1);M=rng.randrange(1,100)
                a,b=r.jet_chart(c,i,k);q=rng.randrange(Q+1)
                reports.append(r.Report(a,b,M,(a*q+b+rng.choice((0,0,1)))%M))
            expected=[q for q in range(Q+1) if all((p.slope*q+p.offset)%p.modulus==p.residue for p in reports)]
            result=r.fiber(c,B,reports)
            self.assertEqual(result["count"],len(expected))
            if expected:
                self.assertEqual(result["first_source"],w.source(expected[0]))
                self.assertEqual(expected,list(range(result["residue"],Q+1,result["modulus"])))

    def test_full_jet_sharp_and_complement_alias(self):
        for w in ((1,2,4),(3,),(4,3,2,1),()):
            c=r.chart(w);word=c["word"];n=word.n
            beta,b=r.jet_chart(c,0,n);M=2**4*3**3
            for q in (0,M-1,M):
                report=r.Report(beta,b,M,(beta*q+b)%M)
                self.assertEqual(r.reduce_report(report),(q%M,M))
            self.assertEqual(r.fiber(c,word.source(M-1),[r.Report(beta,b,M,b%M)])["count"],1)
            self.assertEqual(r.fiber(c,word.source(M),[r.Report(beta,b,M,b%M)])["count"],2)
        c=r.chart((3,));a,b=r.jet_chart(c,0,1)
        self.assertEqual(a,-5)
        self.assertEqual(r.reduce_report(r.Report(a,b,5,b%5)),(0,1))

    def test_shift_rebase_provenance(self):
        for m in range(100):
            c=r.chart(());reports=()
            xs,labels=literal(m,8)
            for i,a in enumerate(labels):
                new,shifted,mark=r.extend_chart(c,a,reports)
                word=new["word"];q=(m-word.U)//word.P
                for old,new_report in zip(reports,shifted):
                    self.assertEqual(old.slope*(2**a*q+mark["k"])+old.offset,
                                     new_report.slope*q+new_report.offset)
                c=new
                beta,b=r.jet_chart(c,0,i+1)
                reports=shifted+(r.Report(beta,b,25,(beta*q+b)%25),)
                fit=r.fiber(c,100,reports)
                self.assertGreater(fit["count"],0)
                if fit["count"]==1:self.assertEqual(fit["first_source"],m)

    def test_talisman_full_jet_and_alias(self):
        src=list(r.DB.CC.talisman_rows(r.DB.TC.SK.CT.birth_bound(4)))[-1]
        for m in range(1,120,2):
            xs,labels=literal(m,5);c=r.chart(labels);w=c["word"]
            val=diff(xs,5)[0];q=(m-w.U)//w.P
            port=r.talisman_jet_report(c,0,5,val,src,81,7)
            result=r.fiber(c,w.source(100),[port["report"]])
            self.assertEqual(result["first_source"],m)
            self.assertEqual(result["count"],1)
            self.assertEqual(r.reduce_report(port["report"]),(q%10368,10368))
            bad=r.talisman_jet_report(c,0,5,val+81,src,81,7)
            self.assertEqual(bad["odd"],port["odd"])
            self.assertNotEqual(bad["binary"],port["binary"])
        c=r.chart((3,));self.assertRaises(ValueError,r.talisman_jet_report,c,0,1,0,src,2,1)

    def test_gamma_reversal_boundary_and_anchor_bridge(self):
        for m in (0,1,2,13,39,47,127):
            _,w=literal(m,8)
            for s,q in ((F(1,2),F(3,4)),(F(-2),F(2,3)),(F(3,2),F(-1,2))):
                g=r.gamma_completion(m,w,q,s)
                for i,x in enumerate(g["states"]):
                    self.assertEqual(g["z"][i],F(2**g["V"][i]*x,3**i))
                if (2*m+1)%3:
                    mark=r.PP.anchor_bridge(m,g["rows"])
                    self.assertEqual(mark["C"],g["word"].C)
                p=r.reverse_extension(g["backward"],F(7,5),s,q)
                self.assertEqual(p["correction"][-1],s*q*F(7,5))
                if s:self.assertNotEqual(p["old"],p["new"][:-1])
        g=r.gamma_completion(0,(2,)*4)
        self.assertEqual(g["states"],(1,)*5)
        self.assertNotEqual(g["kicks"],[0]*4)

    def test_finite_shadows_and_mergers(self):
        for n in range(1,40):
            m=2**(2*n)
            xs,labels=literal(m,n+1)
            self.assertEqual(labels,(2,)*n+(1,))
            self.assertEqual(xs[n],3**n)
        self.assertEqual(literal(1,1)[0][-1],literal(6,1)[0][-1]) # 3 and 13 -> 5
        self.assertNotEqual(literal(1,1)[1],literal(6,1)[1])
        src=list(r.DB.CC.talisman_rows(r.DB.TC.SK.CT.birth_bound(4)))[-1]
        w=r.co_terminal(39,(1,1,1,3),29,(1,2,1),src)
        self.assertEqual((w["a"],w["b"],w["end"]),(4,3,50))
        with self.assertRaises(ValueError):r.co_terminal(39,(1,1,1,3),29,(1,2),src)

    def test_triangular_module_window(self):
        baseline=r.certify_window(400,4,0,1)
        improved=r.certify_window(400,4,3,6)
        self.assertGreaterEqual(len(improved["relations"]),len(baseline["relations"]))
        self.assertGreater(len(improved["relations"]),len(baseline["relations"]))
        for model in (baseline,improved,r.certify_window(400,60,3,6)):
            for m,p in model["powers"].items():
                self.assertEqual(literal(m,p)[0][-1],0)
            for m,rel in model["relations"].items():
                self.assertLess(rel["z"],m)
                self.assertEqual(literal(m,rel["a"])[0][-1],literal(rel["z"],rel["b"])[0][-1])
                self.assertEqual(rel["receipt"]["decoded"],0)
            for m,rep in model["representatives"].items():
                if rep is not None:self.assertIn(rep[0],model["free"])
            self.assertEqual(len(model["representatives"]),401)
        zero=r.certify_window(10,0,0,1)
        self.assertEqual(len(zero["free"]),10)

if __name__=="__main__":unittest.main()
