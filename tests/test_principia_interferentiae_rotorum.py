"""Exact conditional projector / temporal ledger and native CRT diagnostics."""
from collections import Counter
from fractions import Fraction as F
from cmath import exp
from math import pi, prod
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"


def load(name):
    spec=importlib.util.spec_from_file_location(name,P/(name+".py"))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


IR=load("interferentiae_rotorum_probe")
TA=load("transductionis_probe")


def norm(v):
    return sum(x*x for x in v)/len(v)


class TestInterferentiaeRotorum(unittest.TestCase):
    def test_ir01_nested_projectors_innovation(self):
        v=[F(x) for x in (1,5,-3,2,0,9,8,4)]
        p0=[0]*8
        p1=[0,0,0,0,1,1,1,1]
        p2=[0,0,1,2,3,3,4,4]
        x=IR.project(p0,v);y=IR.project(p1,v);z=IR.project(p2,v)
        self.assertEqual(IR.project(p1,y),y)
        self.assertEqual(IR.project(p1,z),y)
        self.assertEqual(IR.project(p2,y),y)
        d1=[b-a for a,b in zip(x,y)]
        d2=[b-a for a,b in zip(y,z)]
        self.assertEqual(sum(a*b for a,b in zip(d1,d2)),0)
        self.assertEqual(norm(z),norm(x)+norm(d1)+norm(d2))
        self.assertEqual(norm(v),norm(z)+norm([a-b for a,b in zip(v,z)]))

    def test_ir01_covariance_and_soft_mask(self):
        V=[F(1),F(2),F(7),F(-3)]
        w=[F(1,10),F(2,10),F(3,10),F(4,10)]
        l=[1,0,1,0]
        mu=sum(a*x for a,x in zip(w,V));p=sum(a*x for a,x in zip(w,l))
        mu2=sum(a*x*y for a,x,y in zip(w,V,l))/p
        self.assertEqual(mu2-mu,(sum(a*x*y for a,x,y in zip(w,V,l))-mu*p)/p)
        # Finite soft score update exactly rational at exp(lambda)=2.
        factors=[2**b for b in l]
        Z=sum(a*b for a,b in zip(w,factors))
        wp=[a*b/Z for a,b in zip(w,factors)]
        self.assertEqual(sum(wp),1)
        self.assertEqual([a>0 for a in wp],[True]*4)
        self.assertEqual(sum(wp[i] for i in (0,2)),2*p/(1+p))

    def test_ir02_past_no_future_leakage(self):
        labs=[0,1,0,0,1]
        v=[F(2),F(6),F(4),F(10),F(8)]
        self.assertEqual(IR.past(labs,v),[0,0,F(2),F(3),F(6)])
        changed=v[:-1]+[F(999)]
        self.assertEqual(IR.past(labs,v),IR.past(labs,changed))
        self.assertNotEqual(IR.project(labs,v),IR.project(labs,changed))

    def test_ir02_exact_signed_temporal_collision(self):
        N=48;T=5
        tape=[q%16 for q in IR.DC.raw_digits(N+T)]
        rows=IR.prequential(tape,N,T)
        for j,row in enumerate(rows):
            words=[tuple(tape[n:n+j]) for n in range(N)]
            C=F(sum(x==y for x in words for y in words),N*N)
            next_words=[tuple(tape[n:n+j+1]) for n in range(N)]
            Cn=F(sum(x==y for x in next_words for y in next_words),N*N)
            self.assertEqual(F(row["C"]),C)
            self.assertEqual(F(row["next_C"]),Cn)
            self.assertEqual(F(row["eta"]),16*Cn/C-1)
            self.assertEqual(F(row["eta"]),F(row["diagonal"])+F(row["signed_past"]))
        self.assertEqual(prod(1+F(row["eta"]) for row in rows),
                         16**T*F(rows[-1]["next_C"]))

    def test_ir02_constant_lock_and_pair_weighting(self):
        rows=IR.prequential([4]*100,90,4)
        self.assertTrue(all(F(r["eta"])==15 for r in rows))
        # Different cardinalities: row-weighted and pair-weighted conditional
        # nonuniformities cannot be interchanged.
        n=[4,2]; ex=[15,7]
        row=F(sum(a*b for a,b in zip(n,ex)),sum(n))
        pair=F(sum(a*a*b for a,b in zip(n,ex)),sum(a*a for a in n))
        self.assertNotEqual(row,pair)

    def test_ir03_native_phase_localization(self):
        B=256;T=2
        labs=IR.history_labels(B,T)
        phases=list(IR.DC.phase_dyadic_intervals(B,8,1,B+1))
        unit=2**64
        pairs=0
        for cell in IR.classes(labs):
            for i in cell:
                for j in cell:
                    if i>=j:continue
                    lo,hi,_=phases[i];p,q,_=phases[j]
                    # interval midpoint circular distance plus half widths
                    d=abs(F(lo+hi-p-q,2*unit))%1
                    err=F(hi-lo+q-p,2*unit)
                    self.assertLess(min(d,1-d)+err,F(4,16**T))
                    pairs+=1
        self.assertGreater(pairs,0)

    def test_ir03_innovation_not_truth(self):
        v=[F(7)]*16
        fine=list(range(16))
        self.assertEqual(IR.project(fine,v),v)
        self.assertEqual(norm(v),49)
        self.assertEqual(norm([a-b for a,b in zip(IR.project(fine,v),
                          IR.project([0]*16,v))]),0)

    def test_ir05_terminal_split_exact(self):
        for B in (8,16,32):
            p,f,u,Q3,Q5,R=IR.terminal_split(B)
            literal=15*TA.exact_states(2*B+1)[-1]
            self.assertEqual((literal-R)%(16**B),0)
            den=literal.denominator
            self.assertEqual(Q3,IR.vp_part(den,3))
            self.assertEqual(Q5,IR.vp_part(den,5))
            for t in range(1,B+1):
                self.assertEqual((p[t-1]+f[t-1]+u/16**t-literal/16**t)%1,0)

    def test_ir05_reference_trace_identity(self):
        # Finite approximate DFT check on fixed phases, independent direct shifts.
        B=16
        a=[exp(2j*pi*((i*i+3*i)%17)/17) for i in range(B)]
        f=[exp(2j*pi*(i%5)/5) for i in range(B)]
        lab=[i%3 for i in range(B)]
        order=list(range(B-1,-1,-1))
        ref,rp,D,hs=IR.reference_mean(a,f,lab,order)
        all_proj=[];all_past=[]
        for s in range(B):
            v=[f[i]*a[(i+s)%B] for i in range(B)]
            all_proj.append(IR.norm2(IR.project(lab,v)))
            all_past.append(IR.norm2(IR.past([lab[i] for i in order],
                                           [v[i] for i in order])))
        self.assertAlmostEqual(ref,sum(all_proj)/B,places=11)
        self.assertAlmostEqual(rp,sum(all_past)/B,places=11)
        self.assertLessEqual(ref,(len(set(lab))*D)**.5+1e-12)
        self.assertLessEqual(rp,3*(hs*D)**.5+1e-12)

    def test_ir05_selected_reference_hostile_control(self):
        # Flat Fourier powers are not enough to suppress selected a*f.
        B=16
        a=[exp(2j*pi*((i*i+3*i)%17)/17) for i in range(B)]
        f=[x.conjugate() for x in a]
        v=[x*y for x,y in zip(a,f)]
        self.assertAlmostEqual(IR.norm2(IR.project([0]*B,v)),1.0)
        ref,_,D,_=IR.reference_mean(a,f,[0]*B,list(range(B)))
        self.assertLess(ref,.5)
        self.assertLessEqual(ref,D**.5+1e-12)

    def test_ir06_actual_finite_reference_diagnostic(self):
        # Finite numerical cross-check only, not an infinite estimate.
        row=IR.reference_rotation_receipt(1024,2,1)
        self.assertGreater(row["selected_projection_approx"],.95)
        self.assertLess(row["reference_projection_approx"],.35)
        self.assertLessEqual(row["reference_projection_approx"],
                             row["projection_reference_bound_approx"]+1e-8)
        self.assertGreater(row["selected_past_approx"],row["reference_past_approx"])


if __name__=="__main__":
    unittest.main()
