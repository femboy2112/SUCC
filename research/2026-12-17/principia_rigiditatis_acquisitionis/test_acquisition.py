import unittest
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import probe as p


class Rigidity(unittest.TestCase):
    def test_actual_active_windows_direct_rational(self):
        U=F(0)
        for N in range(1,101):
            U=16*U+p.cr.force(N)
            d=p.oc.val(U.denominator,3)-p.oc.val(U.numerator,3)
            self.assertGreater(d,0)
            q=3**d
            v=q*U
            b=v.numerator*pow(v.denominator,-1,q)%q
            a,lo,hi=p.active_window(d,b)
            self.assertEqual(a,p.history(N))
            self.assertTrue(lo<=N<hi)
            code=p.from_clock(N,U)
            self.assertEqual(code[:2],(d,b))
            self.assertEqual(p.decode_code(code),N)
            self.assertEqual(p.address_from_clock(U),N)

    def test_complete_modular_record_tables(self):
        total=0
        for a in range(1,11):
            r=p.record_table(a)
            total+=r["count"]
            q=3**a
            if a%2:
                self.assertEqual(r["ranges"],[dict(N=p.oc.birth(a),d=a,leading_unit=1)])
            else:
                self.assertEqual(r["ranges"],[
                    dict(N=p.oc.birth(a),d=a,leading_unit=1),
                    dict(N=(q+1)//2,d=a,leading_unit=2),
                    dict(N=(5*q+3)//8,d=a-1,leading_unit=2)])
        self.assertEqual(total,p.oc.birth(11)-1)

    def test_mod9_pole_table_independent_scan(self):
        for a in (2,4,6,8,10):
            q0=3**(a-1)
            actual=[]
            for N in range(1,p.oc.birth(a+1)):
                for c,D in ((F(4),8*N-7),(F(-1),8*N-3),
                            (F(-1,2),2*N-1),(F(-1,2),4*N-1)):
                    if D%q0==0:
                        x=c*3**a/D
                        actual.append((N,x.numerator*pow(x.denominator,-1,9)%9))
            self.assertEqual(sorted(actual),p.pole_events(a))
            N=(5*3**a+3)//8
            self.assertEqual(sum(pow(16,N-M,9)*r for M,r in actual)%9,6)

    def test_legal_decoder_malformed_and_reduced_alias(self):
        code=p.actual_tag(1)
        self.assertEqual(p.decode_code(code),1)
        with self.assertRaises(ValueError):
            p.decode_code((*code[:-1],4))
        U=p.vc.direct_clock(1)+F(16,9)
        self.assertEqual(p.oc.val(U.denominator,3)-p.oc.val(U.numerator,3),2)
        with self.assertRaises((ValueError,AssertionError)):
            p.address_from_clock(U)
        # Native distinct integers with equal leading ternary unit and
        # terminal residue. Full actual labels and full h distinguish.
        a,b=p.actual_tag(58),p.actual_tag(59)
        y=lambda c: c[2]*c[1]*pow(16,c[3],3**c[0])%3**c[0]
        self.assertEqual((a[0],a[1]%3,y(a)),(b[0],b[1]%3,y(b)))
        self.assertNotEqual(a[-1],b[-1])
        self.assertEqual((p.decode_code(a),p.decode_code(b)),(58,59))
        for N in (1,2,6,7,11,51,58,59,61,92,456):
            c=p.actual_tag(N); B=p.binary_aperture(c[0],c[1])
            z=p.oc.f2(N,B)
            self.assertEqual(p.decode_binary(c[0],c[1],z),N)

    def test_unary_tree_isomorphism_and_refinement(self):
        for B in range(1,11):
            q=2**B
            vals=[p.unary(N,B) for N in range(q)]
            self.assertEqual(set(vals),set(range(q)))
            for N,z in enumerate(vals):
                self.assertEqual(p.inverse_unary(z,B),N)
                self.assertEqual(p.unary(N,B-1),z%(q//2))
                self.assertEqual(p.inverse_unary(z,B-1),N%(q//2))
                h, y=p.cr.mark(N)
                if h<=B:
                    self.assertEqual(z>>h,p.unary((y+1)//2,B-h))
                else:self.assertEqual(z,0)
        # Independently build unary codes of actual long marked histories.
        for k in (1,3,7,27,31,97,871):
            w,_=p.cr.marked_walk(k,15)
            H=0;code=0
            for h in w:
                H+=h;code+=2**(H-1)
            self.assertEqual(p.unary((k+1)//2,H),code)

    def test_source_frame_prefix_isometry(self):
        for B in range(1,9):
            q=2**B
            for N in range(q):
                u=p.oc.f2(N,B)
                v=p.unary(p.oc.invert_binary(p.oc.f2,u,B),B)
                self.assertEqual(v,p.unary(N,B))
                self.assertEqual(p.oc.f2(p.inverse_unary(v,B),B),u)

    def test_real_clock_jump_and_decode_both_directions(self):
        for N,K in ((1,1),(16,24),(24,36),(81,61),(61,46),(59,4),(4,63)):
            U=p.vc.direct_clock(N); V=p.clock_jump(U,N,K)
            self.assertEqual(V,p.vc.direct_clock(K))
            self.assertEqual(p.clock_jump(V,K,N),U)
            self.assertEqual(p.decode_code(p.from_clock(K,V)),K)

    def test_payload_extrema_independent_interval_grid(self):
        mn,mx,loc=p.norm_extrema()
        self.assertEqual((mn,mx),(F(1,7),F(4)))
        self.assertEqual([z for z,_ in loc],[F(3,14),F(11,14)])
        cuts=sorted({F(0),F(1)}|{F(j,2*d) for d in (1,2,3,4,6,7) for j in range(2*d+1)})
        for z in cuts:
            boundaries=sorted({F(0),F(1)}|{(s*z+a)%1 for s in p.vc.du.E for a in (F(0),F(1,2))})
            mid=[(x+y)/2 for x,y in zip(boundaries,boundaries[1:])]
            lengths=[y-x for x,y in zip(boundaries,boundaries[1:])]
            val=sum(w*x*x for w,x in zip(lengths,p.vc.interval_vector(z,mid)))
            self.assertEqual(val,p.vc.gram(z,z))
            self.assertTrue(mn<=val<=mx)

    def test_exact_recharge_bits_and_budget(self):
        for N in (1,4,16,49):
            for ell in (1,2,3,4):
                r=p.recharge(N,12,ell)
                for t,row in enumerate(r["rows"]):
                    self.assertEqual(p.decode_code(row["code"],False),row["N"])
                    self.assertEqual(row["new_depth"]-row["predicted"],row["acquired_bits"])
                    k=2*row["N"]-1
                    bound=4**(ell+1)*(2*N)*F(3,2)**t
                    self.assertLessEqual(F(row["E"]),bound)
                    self.assertLessEqual(F(row["loss"]),F(row["E"]))
                    self.assertLessEqual(F(row["acquired"]),F(row["E_new"]))
                    self.assertLessEqual(abs(F(row["signed_work"])),F(row["E"])+F(row["E_new"]))
                    if ell==1:
                        self.assertEqual(row["predicted"],0)
                        self.assertEqual(F(row["signed_work"]),0)
                k=2*N-1
                for _ in range(ell):k=p.cr.mark((k+1)//2)[1]
                self.assertLessEqual(2**r["acquired_bits"],4**r["steps"]*k)
        # Same actual code/trajectory allows different declared lookahead.
        r1=p.recharge(1,3,1);r2=p.recharge(1,3,2)
        self.assertNotEqual(r1["rows"][0]["E"],r2["rows"][0]["E"])
        self.assertEqual(r1["rows"][0]["code"],r2["rows"][0]["code"])


if __name__=="__main__":
    unittest.main()
