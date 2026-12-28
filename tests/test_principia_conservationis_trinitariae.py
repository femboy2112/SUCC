from itertools import product
from fractions import Fraction as Q
from random import Random
from unittest import TestCase
from observational_succ import ternary_charges as tc
from observational_succ.virtual_diagrams import actual_worldline, WordDiagram, Frame
from observational_succ.quartic_coercivity import Bank
from observational_succ.cucc import Context


class ConservationTests(TestCase):
    def test_triples_and_frame(self):
        for y in range(1,500,2):
            if y%3==0:
                with self.assertRaises(ValueError):
                    tc.RailVertex(y,0)
                continue
            for k in (0,3,33):
                rows=tc.triple(y,k)
                for r in rows:
                    self.assertEqual(r.worldline.states,(r.state,y))
                    f=Frame.constant(1,-1)
                    self.assertEqual(f.forcing(r.worldline.diagram)[0],1-r.discharge_deficit)
                    self.assertEqual(r.pole_numerator*r.discharge_deficit,2*y)
                self.assertEqual(rows[2].state,16*rows[0].state+5)
                self.assertEqual(tc.RailVertex(y,k+3).state-rows[0].state,21*(3*rows[0].state+1))
                self.assertEqual(tc.RailVertex(y,k+3).state%7,rows[0].state%7)
            for length in range(1,14):
                got=tuple(map(sum,zip(*(tc.RailVertex(y,i).current for i in range(length)))))
                self.assertEqual(tc.rail_flux(y,0,length),got)
        # Trimming the first-hit backtrack is a nonzero boundary, not neutrality.
        self.assertEqual(tc.rail_flux(1,1,2),tuple(-v for v in tc.RailVertex(1,0).current))
        self.assertNotEqual(tc.rail_flux(1,1,2),(0,0))
        self.assertEqual(tc.RailVertex(3+2,0).state,3)
        self.assertEqual(tc.RailVertex(5,0).exponent,1)

    def test_cusp_automorphism(self):
        orbits=tc.klein_orbits()
        self.assertEqual(len(orbits),8)
        self.assertEqual(len(set(sum(orbits,()))),24)
        for a,b in sum(orbits,()):
            c,d=tc.klein_rotate((a,b))
            if b:
                self.assertEqual(c*pow(d,-1,7)%7,(4*a*pow(b,-1,7)+1)%7)
        # The actual cusp labels (x,1) and the projective line are different.
        self.assertNotEqual(tc.klein_rotate((1,1)),tc.canonical_vertex(5,1))

    def test_joint_rank_and_mutations(self):
        rnd=Random(716)
        for y in (1,5,7,11,49,343,1001,2**31-1):
            if y%3==0:
                continue
            for h,j in product(range(1,5),repeat=2):
                for mode in (False,True):
                    P=tc.joint_period(y,h,j,normalized=mode)
                    for k in (0,P-1,P, rnd.randrange(10**18)):
                        r3=tc.rail_residue(y,k,3**h)
                        r7=tc.normalized_seven(y,k,j) if mode else tc.rail_residue(y,k,7**j)
                        self.assertEqual(tc.joint_rank(y,h,j,r3,r7,normalized=mode),(k%P,P))
                    # Complete period at manageable depth; no false repeats.
                    if P<=500:
                        image={(tc.rail_residue(y,k,3**h),tc.normalized_seven(y,k,j) if mode else
                               tc.rail_residue(y,k,7**j)) for k in range(P)}
                        self.assertEqual(len(image),P)
        with self.assertRaises(ValueError):
            tc.joint_rank(5,1,1,0,tc.normalized_seven(5,1,1))
        with self.assertRaises(ValueError):
            tc.joint_rank(7,2,1,0,3,normalized=False)
        self.assertEqual(tc.joint_period(49,2,2,normalized=False),9)
        self.assertEqual(tc.joint_period(49,2,2),63)

    def test_fourier_selection(self):
        for h,j in product(range(1,4),repeat=2):
            A,B=3**h,3*7**(j-1)
            P=A*7**(j-1)
            nonzero=[]
            for u,v in product(range(A),range(B)):
                amp=tc.rank_character_sum(h,j,u,v)
                if amp:
                    nonzero.append((u,v))
                self.assertEqual(amp,P if all((k*u*(P//A)+k*v*(P//B))%P==0 for k in range(P)) else 0)
            self.assertEqual(set(nonzero),{(t*3**(h-1),(-t%3)*7**(j-1)) for t in range(3)})

    def test_carry_word_and_address(self):
        groups={}
        for n in range(5):
            for word in product(range(1,7),repeat=n):
                w=WordDiagram(word)
                C=tc.ChargeAddress.from_word(w)
                self.assertEqual(C.word,w)
                for i in range(n+1):
                    self.assertEqual(tc.ChargeAddress.from_word(WordDiagram(word[:i])).then(
                                     tc.ChargeAddress.from_word(WordDiagram(word[i:]))),C)
                groups.setdefault((n,C.ticks),[]).append(C.carry)
        # Check extremes independently on all complete small rank sets.
        for (n,V),xs in groups.items():
            if V-n<=5:
                self.assertEqual(tc.carry_bounds(n,V),(min(xs),max(xs)))
        for x in range(1,2049):
            self.assertEqual(tc.decode_binary_address(*tc.binary_address(x)),x)
        for x in (7,27,165,2**100-1):
            w=actual_worldline(x,16)
            self.assertEqual(tc.ChargeAddress.from_word(w.diagram).bind_endpoint(w.states[-1]),w)
        w=tc.root_world((1,1,0,0,0))
        self.assertEqual(w.source,7)
        self.assertEqual(tc.root_indices(w),(1,1,0,0,0))
        self.assertEqual(tc.ChargeAddress.from_word(w.diagram),tc.ChargeAddress(5,11,347))
        for a in ((0,),(1,0,0)):
            with self.assertRaises(ValueError):
                tc.root_world(a)
        with self.assertRaises(ValueError):
            tc.ChargeAddress.from_word(WordDiagram((2,))).bind_endpoint(1,first_hit=True)
        self.assertEqual(tc.ChargeAddress(2,11,131).bind_endpoint(1).source,213)
        self.assertEqual(tc.ChargeAddress(2,11,5).bind_endpoint(1).source,227)
        with self.assertRaises(ValueError):
            tc.ChargeAddress(3,4,20)

    def test_paid_carry_and_chronological_charge(self):
        bank=Bank(((5,1),(7,1),(11,1)))
        ctx=Context("selected 7","test run","odd steps")
        for indices in ((),(1,),(1,1,0,0,0),(5,)):
            w=tc.root_world(indices)
            addr=tc.ChargeAddress.from_word(w.diagram)
            for s in (-2,0,1,3):
                tape=tc.paid_charge_tape(w,ctx,bank,bank.epoch,s)
                self.assertEqual(tape["context"],ctx)
                self.assertEqual(tape["raw"]["carries"],w.carries)
                self.assertEqual(tc.recover_paid_address(addr.rank,addr.ticks,1,bank,
                    bank.residues(tape["recovered"]["carries"][-1]),first_hit=True),w)
        w=actual_worldline(7,7)
        with self.assertRaises(ValueError):
            tc.paid_charge_tape(w,ctx,bank,bank.epoch-1,1)
        with self.assertRaises(ValueError):
            tc.recover_paid_address(5,100,1,bank,bank.residues(347),first_hit=True)
        # Same carry residue can be encountered at an unpaid precision;
        # changing the endpoint or a rank cannot silently certify source.
        with self.assertRaises(ValueError):
            tc.recover_paid_address(5,11,1,bank,bank.residues(348),first_hit=True)
        u,v=tc.same_rank_alias(bank)
        self.assertNotEqual(u.source,v.source)
        self.assertEqual(len(u.diagram.word),len(v.diagram.word))
        self.assertEqual(sum(u.diagram.word),sum(v.diagram.word))
        self.assertEqual(u.carries[-1]%bank.modulus,v.carries[-1]%bank.modulus)
        with self.assertRaises(ValueError):
            tc.recover_paid_address(2,sum(u.diagram.word),1,bank,bank.residues(u.carries[-1]),first_hit=True)
