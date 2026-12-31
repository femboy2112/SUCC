import unittest
from itertools import product
from fractions import Fraction as F
from math import prod
from observational_succ.talisman_aperture_decoder import *

def lanes(word):
    """Independent direct affine difference construction."""
    a=affine_word(word[:-1]);b=affine_word(word[1:])
    C=[0];B=[0];oldC=oldB=0
    for (A,H,c),(Q,_,d) in zip(a[1:],b[1:]):
        z=c-d;w=(c+1-2**A-d-1+2**Q)//2
        C.append(z-3*oldC);B.append(w-3*oldB);oldC=z;oldB=w
    return tuple(C),tuple(B)

class Aperture(unittest.TestCase):
    def test_native_gamma_word_and_mutations(self):
        # All words of length 1..5, independent full affine lane construction.
        for n in range(1,6):
            for a in product(range(1,5),repeat=n):
                C,B=lanes(a);g=gamma_word(C,B)
                if len(set(a))==1:
                    self.assertIsNone(g["letters"])
                    g=gamma_word(C,B,a[0])
                self.assertEqual(g["letters"],a)
                self.assertEqual(gamma_word(C,B,a[0])["letters"],a)
        for x in (1,3,5,27,703,10087,6171):
            t=lag_one(x,30);C=t["C_impulse_delta"];B=t["B_impulse_delta"]
            g=gamma_word(C,B,t["letters"][0])
            self.assertEqual(g["letters"],t["letters"])
            if len(C)>2:
                c=list(C);c[2]+=1
                with self.assertRaises(ValueError):gamma_word(c,B)
        with self.assertRaises(ValueError):gamma_word((0,0),(0,-5))

    def test_arbitrary_word_cylinder(self):
        for n in range(4):
            for a in product(range(1,4),repeat=n):
                r,M=word_origin(a);self.assertTrue(r%2 and 0<r<M)
                for x in range(1,2*M,2):
                    u=x;w=[]
                    for _ in a:
                        b,u=odd_arrow(u);w.append(b)
                    self.assertEqual(tuple(w)==a,x%M==r)

    def test_crt_decoder_exhaustive_small_period(self):
        for x,n,d in product((1,3,5,7,11),(1,2),(1,2,3)):
            t=lag_one(x,n);a=t["letters"][:n]
            allreports=paid_reports(t,n,d)+paid_reports(t,n,d,delta=True)
            # fixed independent families, not a fitted seed-specific choice.
            for reports in ((),allreports[:2],allreports[2:4],allreports[-2:],allreports[::3],allreports):
                D=compile_history(a,reports)
                b,e=D["origin_exponents"];M=D["origin_step"]
                # use independent full path simulation on a complete CRT period
                for y in range(1,M+1,2):
                    u=y;w=[];states=[u]
                    for _ in a:
                        c,u=odd_arrow(u);w.append(c);states.append(u)
                    ok=tuple(w)==a
                    for r in reports:
                        z=states[r.clock] if r.kind=="state" else states[r.clock]-states[r.clock+1]
                        ok=ok and z%r.prime**r.depth==r.residue
                    self.assertEqual(ok,y==D["origin_residue"])
                R=target(D,d,d)["rank"];seen=set()
                for j in range(R):
                    y=D["origin_residue"]+M*j;u=y
                    for _ in a:_,u=odd_arrow(u)
                    v=(u%2**d,u%3**d);seen.add(v)
                    self.assertEqual(target_residue(D,d,d,j),v)
                    self.assertEqual(recover_index(D,d,d,v),j)
                self.assertEqual(len(seen),R)
        with self.assertRaises(ValueError):compile_history((2,),[Report(0,0,"state",2,3,5)])
        with self.assertRaises(ValueError):compile_history((2,),[Report(0,1,"state",3,1,2)])
        with self.assertRaises(ValueError):compile_history((2,),[Report(0,1,"delta",2,1,0)])

    def test_native_side_information_exact_delta(self):
        for x,n in product((1,3,27,703,10087,6171),(6,12,24)):
            t=native_decoder(x,n,8,extra=128)
            a=t["gamma"]["letters"];c=t["cases"]
            self.assertEqual(c["states_current"]["target"]["rank"],1)
            self.assertEqual(c["deltas_current"]["target"]["rank"],1)
            self.assertEqual(c["states_next"]["target"]["rank"],2**min(a[n],7))
            self.assertEqual(c["deltas_next"]["target"]["rank"],2**min(a[n],7))
            self.assertEqual(c["precise_anchor_next"]["target"]["rank"],1)
            self.assertEqual(t["exact_paid_transverse"]["origin"],x)
        for x in range(1,100,2):
            a,y=odd_arrow(x)
            for d in range(1,9):
                D=compile_history((),(Report(0,0,"state",2,d,x%2**d),Report(1,0,"state",3,d,x%3**d)))
                G=predict_next(D,d,d)
                if a<d:self.assertEqual(G["clock"]["known"],a)
                else:self.assertIsNone(G["clock"]["known"])
                if G["target"] and G["target"]["unique"]:
                    self.assertEqual(target_residue(G["decoder"],d,d),(y%2**d,y%3**d))
        # Blind exact two-difference inverse, including constant nontrivial words.
        for word in ((1,)*5,(2,)*5,(3,)*5,(4,)*5,(2,1,4,2,3)):
            x,M=word_origin(word);x+=M
            t=lag_one(x,4);C,B=t["C_impulse_delta"],t["B_impulse_delta"]
            D=tuple((i,t["states"][i]-t["states"][i+1]) for i in (0,1))
            E=decode_full_paid(C,B,D)
            self.assertEqual(E["origin"],x);self.assertEqual(E["states"],t["states"])
        t=lag_one(1,4)
        self.assertEqual(decode_full_paid(t["C_impulse_delta"],t["B_impulse_delta"],((0,0),))["origin"],1)
        # same paid word and finite reports, changed source, same decoder
        a=(2,)*4;D=compile_history(a,[Report(0,0,"state",2,4,1),Report(1,0,"state",3,4,1)])
        x=D["origin_residue"];M=D["origin_step"]
        self.assertEqual(bounded_origin(D,x,x+M-1)["origin"],x)
        self.assertEqual(bounded_origin(D,x,x+M)["count"],2)
        with self.assertRaises(ValueError):exact_delta_origin((2,),0,1) # actually gives x=5, a=4, inconsistent

    def test_refinement_and_zeta(self):
        t=lag_one(27,12);a=t["letters"][:12]
        D=compile_history(a,paid_reports(t,12,8,indices=(0,)))
        q=refine_decode(D,paid_reports(t,12,8,delta=True),8,8)
        self.assertEqual(q["before_rank"],128);self.assertEqual(q["after_rank"],1)
        R=q["before_rank"];allowed={ (q["index_shift"]+q["index_stride"]*i)%R for i in range(R)}
        self.assertEqual(len(allowed),q["after_rank"])
        for s in (2,3,4):
            lo=zeta_bracket(D,s,8);hi=zeta_bracket(D,s,64)
            self.assertLessEqual(lo["lower"],hi["lower"])
            self.assertGreaterEqual(lo["upper"],hi["upper"])
        for R,L in product(range(1,12),repeat=2):
            C=conditional_cohort(R,L)
            self.assertEqual(C["target_rank"],C["common_rank"]*C["conditional_rank"])
        for i in (1,8,16,64):gamma_force_replay(i)

    def test_zeno_adelic_and_real(self):
        for x in range(1,100,2):
            t=zeno_adelic_step(x,6);self.assertTrue(t["arrow_walk"][-1]["bound_certified"])
            self.assertEqual(t["arrow_walk"][-1]["crt"],odd_arrow(x)[1])
        for n in range(1024):
            c=gamma_cell(n);self.assertEqual(decode_cell(c["center"]),n)
        for n in (2**128,2**1024-1,nat_address((19,1,100,3,12))):
            c=gamma_cell(n);self.assertEqual(decode_cell(c["center"]),n)
        for row in ((),(0,1,-1,2**1024),tuple(range(-40,40))):
            c=rail_cell(row);self.assertEqual(decode_rail(c["center"]),row)
        # No continuous extension at real accumulation-point u=1.
        for j in range(1,10):
            x=(2**(2*j)-1)//3
            self.assertEqual(zeno_step(x)["output"],1)
            self.assertEqual(zeno_step(4*j+3)["letter"],1)
        with self.assertRaises(ValueError):decode_cell(0)
        with self.assertRaises(ValueError):adelic_arrow(2,3,0,3)

if __name__=="__main__":unittest.main()
