"""Exact finite discriminators. Run with unittest discovery from repo root."""
from dataclasses import replace
from fractions import Fraction as Q
from itertools import product
import unittest

from observational_succ.ascensio_observers import (
    gamma, gamma_shape_depth, gamma_input_depths, masked_family, first_birth,
)
from observational_succ.cucc import actual_word
from observational_succ.marked_affine import Affine23, MarkedPath, diagonal
from observational_succ.triadic_realization import (
    Cubic, PackedPath, PackedGamma, clear_tape, pack_affine, unpack_affine,
    compose_affine, cubic_gamma, tl_depths, exponent_class,
    earliest_exponent_epoch, decode_bounded_exponent, legal_ternary_seed,
    cycle_candidate, unit_period, exponent_from_talisman,
    word_gamma_depth, word_gamma_witness, asymmetric_exponent_class, asymmetric_collision,
)


class TriadicRealizationTests(unittest.TestCase):
    def test_field_chart_not_product(self):
        one, t = Cubic(1), Cubic(0, 1)
        self.assertEqual(t*t*t, t+one)
        # Independent finite polynomial arithmetic: no nonzero zero-divisors.
        vals = [Cubic(*v) for v in product(range(3), repeat=3)]
        for a, b in product(vals[1:], repeat=2):
            self.assertNotEqual((a*b).residue(1), Cubic())
        self.assertNotEqual(Cubic(1)*Cubic(0,1), Cubic())  # coordinate product mutant
        for a, b, c in product(vals[1:5], repeat=3):
            self.assertEqual((a*b)*c, a*(b*c))

    def test_exact_marked_replay_and_mutant(self):
        count = 0
        for seed in range(1, 200, 2):
            for n in range(7):
                w, _ = actual_word(seed, n)
                path = MarkedPath(diagonal(seed,"TR test",9), w)
                code = PackedPath.from_path(path)
                self.assertEqual(code.decode(), path)
                self.assertEqual(unpack_affine(code.affine), Affine23.word(w))
                self.assertEqual(
                    compose_affine(pack_affine(Affine23.word(w[:n//2])),
                                   pack_affine(Affine23.word(w[n//2:]))),
                    code.affine)
                with self.assertRaises(ValueError):
                    replace(code, affine=code.affine+Cubic(0,0,1)).decode()
                with self.assertRaises(ValueError):
                    replace(code, reciprocal=code.reciprocal+Cubic(0,0,1)).decode()
                count += 1
        self.assertEqual(count,700)
        w = Affine23.word((1,2,-1,3))
        self.assertEqual(unpack_affine(pack_affine(w)),w)
        self.assertEqual(unpack_affine(pack_affine(w.inverse())),w.inverse())
        self.assertEqual(compose_affine(pack_affine(w),pack_affine(w.inverse())),Cubic())

    def test_gamma_both_boundaries_all_lanes_and_scale(self):
        for start,n in ((0,0),(0,7),(5,10),(19,12)):
            w = PackedGamma.native(start,n)
            w.verify()
            scale, z = clear_tape(w.tape)
            self.assertEqual(tuple(a.scale(Q(1,scale)) for a in z),w.tape)
            for future,rho in ((False,16),(True,Q(1,16))):
                for s in (-3,0,1,Q(1,3),Q(-2,7)):
                    packed = cubic_gamma(w.tape,s,rho,future=future)
                    lanes = tuple(zip(*(v.coordinates for v in w.tape)))
                    direct = tuple(Cubic(*a) for a in zip(*(
                        gamma(l,s,rho,future=future) for l in lanes)))
                    self.assertEqual(packed,direct)
                    self.assertEqual(cubic_gamma(packed,-s,rho,future=future),w.tape)
            changed = w.tape[:-1]+(w.tape[-1]+Cubic(0,1,0),)
            with self.assertRaises(ValueError):
                replace(w,tape=changed).verify()
            if n:
                r = w.signed_lanes[0]
                # Zero total change; still a different source.
                changed = ((r[0]+1,r[1]-1,*r[2:]),)+w.signed_lanes[1:]
                with self.assertRaises(ValueError):
                    replace(w,signed_lanes=changed).verify()

    def test_talisman_shape_gate_keeps_triple_precision_cost(self):
        d = tl_depths(3)
        self.assertEqual(d,(0,0,1,1))
        self.assertEqual(gamma_shape_depth(d,3),2)
        for s in range(-18,19):
            required = gamma_input_depths(d,3,s,16)
            self.assertEqual(required==d,s%9==0)
            self.assertEqual(gamma_input_depths(d,3,s,Q(1,16),future=True),d)
            # Exact residue mutation on every lane and every input column.
            for j in range(len(d)):
                for rail in range(3):
                    base = [Cubic() for _ in d]
                    value = [0,0,0]
                    value[rail]=3**d[j]
                    base[j]=Cubic(*value)
                    actual = cubic_gamma(base,s,16)
                    invisible = all(z.residue(e)==Cubic() for z,e in zip(actual,d))
                    self.assertEqual(invisible,required[j]==d[j])

    def test_exponent_class_against_unit_enumeration(self):
        for d in range(1,6):
            m,p=3**d,unit_period(d)
            self.assertEqual(len({pow(2,a,m) for a in range(p)}),p)
            for x in (0,1,7,23,m-1):
                for a in range(1,p+1):
                    y=(3*x+1)*pow(pow(2,a,m),-1,m)%m
                    self.assertEqual(exponent_class(x,y,d),(a%p,p))
                    self.assertEqual(decode_bounded_exponent(x,y,d,p),a)
        with self.assertRaises(ValueError):
            exponent_class(1,3,2)
        with self.assertRaises(ValueError):
            decode_bounded_exponent(1,1,1,3)

    def test_native_paid_talisman_and_sharp_legal_collision(self):
        for d in range(1,6):
            p,m=unit_period(d),3**d
            epoch=first_birth(3,d)
            self.assertEqual(earliest_exponent_epoch(p),(epoch,d))
            self.assertGreater(earliest_exponent_epoch(p+1)[0],epoch)
            for a in (1,2,p,p+1):
                x,y=(legal_ternary_seed((a+j*p,2),7,d) for j in (0,1))
                u,v=(tuple(int(z.arch) for z in w.replay()) for w in (x,y))
                self.assertEqual(tuple(t%m for t in u),tuple(t%m for t in v))
                sheet=masked_family(epoch,((3,d),),{"left":u[0],"right":u[1]})
                r,s=(z[0] for _,z in sheet.rows)
                self.assertEqual(exponent_from_talisman(epoch,d,r,s),(a%p,p))
                with self.assertRaises(ValueError):
                    exponent_from_talisman(epoch-1,d,r,s)
                with self.assertRaises(ValueError):
                    exponent_from_talisman(epoch,d,r,Q(1,2*m))
                # p and p+1 cap differ even when input and future masks agree.
                self.assertNotEqual(x.labels,y.labels)
                self.assertEqual(exponent_class(v[0],v[1],d),(a%p,p))

    def test_asymmetric_exponent_aperture(self):
        for e,f in product(range(6),repeat=2):
            a,b=asymmetric_collision(e,f)
            u,v=(tuple(int(z.arch) for z in w.replay()) for w in (a,b))
            self.assertEqual(u[0]%3**e,v[0]%3**e)
            self.assertEqual(u[1]%3**f,v[1]%3**f)
            ar,period=asymmetric_exponent_class(u[0]%3**e,e,u[1]%3**f,f)
            br,period2=asymmetric_exponent_class(v[0]%3**e,e,v[1]%3**f,f)
            self.assertEqual((ar,period),(br,period2))
            self.assertEqual(b.labels[0]-a.labels[0],period)
            self.assertEqual(ar,a.labels[0]%period)
        self.assertEqual(earliest_exponent_epoch(1),(0,0))

    def test_other_prime_and_archimedean_boundary(self):
        for d,q in product(range(1,7),(5,7,11,13)):
            x=legal_ternary_seed((1,2,1),1,d)
            seed=int(x.start.arch)
            other=MarkedPath(diagonal(seed+2**(sum(x.labels)+1)*3**d,
                                      x.start.source_id,x.start.epoch),x.labels)
            u,v=(tuple(int(z.arch) for z in w.replay()) for w in (x,other))
            self.assertEqual(tuple(a%3**d for a in u),tuple(b%3**d for b in v))
            self.assertNotEqual(u[0]%q,v[0]%q)
            self.assertEqual(v[-1]-u[-1], (v[0]-u[0])*Q(3**3,2**4))

    def test_sharp_fixed_word_gamma_uses_realized_not_product_kernel(self):
        from math import comb
        def v3(n):
            k=0
            while n%3==0:
                n//=3
                k+=1
            return k
        for word in ((1,2,1),(3,1,5),(2,2,2),()):
            n=len(word)
            schedules=(tuple([0]*(n+1)),tuple(range(n+1)),tuple([2]*(n+1)))
            for ins,outs,s,future in product(schedules,schedules,(-2,0,1,3,9),(False,True)):
                rho=Q(1,16) if future else 16
                supplied,required=word_gamma_depth(word,ins,outs,s,rho,future=future)
                # Independent derivative of the row: integer binomial formula.
                vs=[sum(word[:j]) for j in range(n+1)]
                vals=[]
                for i in range(n+1):
                    row=Q(0)
                    for j in range(n+1):
                        k=(j-i) if future else (i-j)
                        if k>=0:
                            c=comb(s+k-1,k) if s>0 else (-1)**k*comb(-s,k)
                            row+=c*rho**k*Q(3**j,2**vs[j])
                    if row:
                        vals.append(outs[i]-v3(abs(row.numerator))+v3(row.denominator))
                self.assertEqual(required,max([0]+vals))
                if supplied<required:
                    a,b=word_gamma_witness(word,ins,outs,s,rho,future=future)
                    u,v=(tuple(int(z.arch) for z in w.replay()) for w in (a,b))
                    self.assertTrue(all((y-x)%3**e==0 for x,y,e in zip(u,v,ins)))
                    g,h=(gamma(w,s,rho,future=future) for w in (u,v))
                    self.assertTrue(any((y-x)%3**e!=0 for x,y,e in zip(g,h,outs)))
                else:
                    with self.assertRaises(ValueError):
                        word_gamma_witness(word,ins,outs,s,rho,future=future)
        bank=tl_depths(3)
        self.assertEqual(word_gamma_depth((1,2,1),bank,bank,1),(0,1))
        self.assertEqual(word_gamma_depth((1,2,1),bank,bank,1,Q(1,16),future=True),(0,0))

    def test_periodic_shadow_is_not_integer_cycle(self):
        self.assertEqual(cycle_candidate((1,)),(Q(-1),False))
        self.assertEqual(cycle_candidate((2,)),(Q(1),True))
        self.assertEqual(cycle_candidate((3,)),(Q(1,5),False))
        for n in range(1,5):
            for word in product((1,2,3,4),repeat=n):
                x,legal=cycle_candidate(word)
                self.assertEqual(Affine23.word(word).affine(x),x)
                self.assertNotEqual(x.denominator%3,0)
                self.assertEqual(legal,x>0 and x.denominator==1)
                # Independent finite contraction for every seed: n new digits.
                a=Affine23.word(word).affine
                self.assertEqual(a(3)-a(0),Q(3**(n+1),2**sum(word)))


if __name__ == "__main__":
    unittest.main()
