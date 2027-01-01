"""Exact source, frame, Fourier contraction, cyclic and paid-port controls."""
from fractions import Fraction as Q
from itertools import product
from unittest import TestCase
from random import Random

from observational_succ import virtual_diagrams as vd
from observational_succ.klein_collatz import WordMark
from observational_succ.quartic_coercivity import expanded, recover_mark


class VirtualDiagramTests(TestCase):
    def test_actual_word_and_retarded_terms(self):
        for seed in (1,3,7,27,165,2**50-1,2**70+1):
            world=vd.actual_worldline(seed,20)
            w=world.diagram
            self.assertEqual(w.matrix,expanded(w.word).matrix)
            self.assertEqual(w.binary_class[0],seed%w.binary_class[1])
            for j in (0,1,7,20):
                left,right=vd.WordDiagram(w.word[:j]),vd.WordDiagram(w.word[j:])
                self.assertEqual(left.then(right),w)
                A,B,C=left.prefixes[-1]
                a,b,c=right.prefixes[-1]
                self.assertEqual((a*A,b*B,a*C+B*c),w.prefixes[-1])
            frames=(vd.Frame.constant(20,0),vd.Frame.constant(20,-1),
                    vd.Frame.constant(20,Q(-1,3)),
                    vd.Frame(tuple(Q(i*i-3,7) for i in range(21))),
                    vd.Frame(tuple(world.states))) # co-moving, all vertices invisible
            for f in frames:
                line,terms,boundary=vd.diagram_terms(w,seed,f)
                self.assertEqual(line+sum(terms)+boundary,world.states[-1])
                for u,y,(A,B,C) in zip(f.translate(world),world.states,f.coarse_marks(w)):
                    self.assertEqual(B*u,A*(seed-f.centers[0])+C)
            self.assertEqual(frames[-1].forcing(w),(Q(0),)*20)
        w=vd.actual_worldline(7,5)
        self.assertEqual(w.states,(7,11,17,13,5,1))
        line,terms,boundary=vd.diagram_terms(w.diagram,7,vd.Frame.constant(5,-1))
        self.assertEqual((line,terms,boundary),(Q(243,256),(Q(0),Q(0),Q(9,256),Q(9,64),Q(7,8)),Q(-1)))
        context=vd.Context("selected 7","run A","ordinary odd-step")
        left=vd.MarkedSegment(context,w,0,2,vd.Frame.constant(2,-1))
        right=vd.MarkedSegment(context,w,2,5,vd.Frame.constant(3,-1))
        self.assertEqual(left.then(right).evaluate(),(line,terms,boundary))
        with self.assertRaises(ValueError):
            left.then(vd.MarkedSegment(vd.Context("selected 7","run B","ordinary odd-step"),w,2,5,vd.Frame.constant(3,-1)))
        with self.assertRaises(ValueError):
            left.then(vd.MarkedSegment(context,w,2,5,vd.Frame.constant(3,0)))
        root=vd.actual_worldline(1,4)
        ctx=vd.Context("root","replay","odd-step")
        with self.assertRaises(ValueError):
            vd.MarkedSegment(ctx,root,0,1,vd.Frame.constant(1,0)).then(vd.MarkedSegment(ctx,root,2,3,vd.Frame.constant(1,0)))
        with self.assertRaises(ValueError):
            vd.WordDiagram((2,)).bind(7)
        with self.assertRaises(ValueError):
            vd.Worldline(w.diagram,7,(7,11,17,13,5,3))

    def test_paid_binary_gate_and_full_word(self):
        count=0
        for n in range(1,4):
            for word in product((1,2,3),repeat=n):
                w=vd.WordDiagram(word)
                for M in (5,7,11):
                    for r in range(M):
                        seed=vd.sew_binary(w,r,M)
                        tape=vd.legal_residue_tape(w,seed,M)
                        line=w.bind(seed)
                        self.assertEqual(tuple(v for v,m in tape),tuple(x%m for x,(_,m) in zip(line.states,tape)))
                        self.assertEqual(tape[0][1],2**(sum(word)+1)*M)
                        self.assertEqual(tape[-1][1],2*M)
                        with self.assertRaises(ValueError):
                            vd.legal_residue_tape(w,(seed+2**sum(word)*M)%tape[0][1],M)
                        count+=1
        self.assertEqual(count,897)
        # Same good-prime source residue, different binary word legality.
        self.assertEqual(7%385,392%385)
        with self.assertRaises(ValueError):
            vd.WordDiagram((1,)).bind(392)

    def test_moving_poles_and_relative_characters(self):
        seen_divisible=set()
        for seed in range(1,100,2):
            world=vd.actual_worldline(seed,8)
            rows=vd.pole_records(world)
            prev=Q(0)
            for i,row in enumerate(rows):
                A,B,C=world.diagram.prefixes[i]
                self.assertEqual(row.pole-prev,-Q(B,3*A))
                self.assertEqual(vd.valuation(row.pole,3),-(i+1))
                self.assertEqual(vd.valuation(seed-row.pole,2),row.ticks)
                self.assertEqual((seed-row.pole)*Q(3**row.cut,2**row.ticks),world.states[i+1])
                self.assertEqual(row.relative_signs[1],row.relative_signs[0]*row.relative_signs[2])
                seen_divisible.update(p for p,d in zip((5,7,11),row.good_prime_depths) if d>0)
                prev=row.pole
            for i,row in enumerate(vd.observer_anchors(world)):
                self.assertEqual(row.coordinate,Q(3*(world.states[i]+1),2))
                self.assertEqual(row.separation*world.altitudes[i],Q(2*seed,3))
                prefix=vd.WordDiagram(world.diagram.word[:i])
                self.assertEqual(row.expansion,vd.pulled_zero(prefix,vd.Frame.constant(i,-1))-1)
                self.assertEqual(row.discharge,vd.pulled_zero(prefix,vd.Frame.constant(i,Q(-1,3)))-Q(1,3))
                self.assertEqual(row.expansion,Q(row.cleared_expansion,row.cleared_denominator))
                self.assertEqual(row.discharge,Q(row.cleared_discharge,row.cleared_denominator))
        self.assertEqual(seen_divisible,{5,7,11})
        # Arbitrary frame target changes preimage at exact 2/3 depths.
        w=vd.WordDiagram((1,2,3))
        f=vd.Frame((Q(3),Q(0),Q(0),Q(1)))
        g=vd.Frame((Q(3),Q(0),Q(0),Q(3)))
        delta=vd.pulled_zero(w,g)-vd.pulled_zero(w,f)
        self.assertEqual((vd.valuation(delta,2),vd.valuation(delta,3)),(7,-3))

    def test_frame_current_and_localized_ward(self):
        for seed in (1,3,7,27,165,999):
            world=vd.actual_worldline(seed,17)
            z=vd.Frame.constant(17,0)
            e=vd.Frame.constant(17,-1)
            j0,_,_=vd.frame_charges(world,z)
            jm,_,_=vd.frame_charges(world,e)
            self.assertEqual(jm,tuple(Q(2**a-2,3)/h for a,h in zip(world.diagram.word,world.altitudes)))
            for c in (Q(-1,3),Q(-1,2),0,-1):
                f=vd.Frame.constant(17,c)
                got,_,_=vd.frame_charges(world,f)
                self.assertEqual(got,tuple((1+c)*p-c*q for p,q in zip(j0,jm)))
                self.assertTrue(all(j>=0 for j in got))
                mask=tuple(int((x+1)%3==0) for x in world.states[:-1])
                l,r=vd.localized_ward(world,f,mask)
                self.assertEqual(l,r)
            moving=vd.Frame(tuple(Q(i-6,3) for i in range(18)))
            self.assertEqual(*vd.localized_ward(world,moving,tuple(range(17))))
        self.assertLess(vd.frame_charges(vd.actual_worldline(3,1),vd.Frame.constant(1,-2))[0][0],0)
        self.assertLess(vd.frame_charges(vd.actual_worldline(5,1),vd.Frame.constant(1,1))[0][0],0)
        self.assertEqual(vd.frame_charges(vd.actual_worldline(7,2),vd.Frame.constant(2,-1))[0],(0,0))
        flux=vd.finite_flux(vd.actual_worldline(7,5))
        self.assertEqual(flux["exponentiated_balance"],Q(4,3)**5)
        self.assertLess(flux["beta"],0)
        with self.assertRaises(ValueError):
            vd.finite_flux(vd.actual_worldline(7,2))

    def test_character_ward_fourier_and_seam(self):
        rnd=Random(1107)
        bank=vd.Bank(((5,1),(7,1),(11,1)))
        for i in range(400):
            n=rnd.randrange(0,9)
            w=vd.WordDiagram(tuple(rnd.randrange(1,8) for _ in range(n)))
            x=rnd.randrange(-10**8,10**8)
            j=tuple(rnd.randrange(-30,31) for _ in range(n+1))
            f=vd.Frame(tuple(Q(rnd.randrange(-20,21),3) for _ in range(n+1)))
            M=bank.modulus
            p,parts=vd.crt_character(w,x,j,bank,f)
            self.assertEqual(p.exponent,vd.forward_character(w,x,j,M)[0])
            self.assertEqual(sum((v.turn for v in parts),Q(0))%1,p.turn)
            scaled=vd.affine_character_rule(w,x,j,M,f,tuple(Q((-1)**l*2**(l%4),3) for l in range(n+1)))
            self.assertEqual(scaled.exponent,p.exponent)
        for p in (5,7,11):
            for w in (vd.WordDiagram(()),vd.WordDiagram((1,)),vd.WordDiagram((2,3))):
                n=len(w.word)
                j=tuple(range(2,2+n+1))
                f=vd.Frame(tuple(Q(i-2,3) for i in range(n+1)))
                for x in (0,4,p-1):
                    got,factor=vd.prime_fourier_histogram(w,x,j,p,f)
                    phase=vd.forward_character(w,x,j,p)[0]
                    target=tuple(factor*(int(k==phase)-int(phase==p-1)) for k in range(p-1))
                    self.assertEqual(got,target)
        # Dropping the frame phase is observable, not an innocent convention.
        w=vd.actual_worldline(7,5)
        j=(0,0,0,0,0,1)
        phase=vd.character_rule(w.diagram,7,j,385,vd.Frame.constant(5,-1))
        self.assertEqual(phase.exponent,1)
        self.assertEqual((phase.source_phase+sum(phase.vertex_phases))%385,2)
        with self.assertRaises(ValueError):
            vd.affine_character_rule(w.diagram,7,j,385,vd.Frame.constant(5,0),(5,)*6)
        with self.assertRaises(ValueError):
            vd.character_rule(w.diagram,7,j,385,vd.Frame.constant(5,Q(1,7)))

    def test_cycle_trace_and_frame_hostile(self):
        for word in ((2,),(2,3),(1,1,2),(1,3,2),(2,2,4),(3,3)):
            w=vd.WordDiagram(word)
            n=len(word)
            for M in (5,7,11,23,35,49,77,385):
                for j in ((0,)*(n+1),tuple(range(n+1))):
                    f=vd.Frame(tuple(Q(i-4,2) for i in range(n+1)))
                    trace=vd.loop_rule(w,j,M,f)
                    exponents=[]
                    for x in range(M):
                        e,states=vd.forward_character(w,x,j,M)
                        if states[-1]==x:
                            exponents.append(e)
                    self.assertEqual(trace.count,len(exponents))
                    if trace.amplitude_weight:
                        self.assertEqual(exponents,[trace.phase]*trace.amplitude_weight)
                    elif exponents:
                        # Exact cancellation: complete uniform orbit of a nontrivial subgroup.
                        from collections import Counter
                        counts=Counter(exponents)
                        self.assertGreater(len(counts),1)
                        self.assertEqual(len(set(counts.values())),1)
                        step=M//len(counts)
                        self.assertEqual(len({e%step for e in counts}),1)
        w=vd.WordDiagram((2,3)) # C=7,D=23
        self.assertEqual(vd.formal_cycle(w),Q(7,23))
        self.assertEqual(vd.cycle_frame_denominator(w,Q(2,4)),23)
        self.assertEqual(vd.cycle_frame_denominator(w,Q(7,23)),1)
        self.assertEqual(vd.loop_rule(w,(0,0,0),23,vd.Frame.constant(2,0)).count,0)
        shift=7*pow(32,-1,23)%23
        f=vd.Frame((Q(0),Q(0),Q(shift)))
        self.assertEqual(vd.loop_rule(w,(0,0,0),23,f).count,0)
        self.assertEqual(vd.loop_rule(w,(0,0,0),23,f,endpoint_shift=shift).count,23)
        # The naive closing of differently shifted coordinates manufactured a trace.
        with self.assertRaises(ValueError):
            vd.loop_rule(w,(0,0,0),23,vd.Frame.constant(2,Q(7,23)))
        self.assertEqual(vd.loop_rule(w,(0,0,0),5,vd.Frame.constant(2,Q(7,23))).count,1)

    def test_gamma_talisman_and_anchor_read(self):
        for seed in (7,27,165,2**30-1):
            w=vd.actual_worldline(seed,12)
            bank=vd.Bank(((5,1),(7,1),(11,1)))
            M=bank.modulus
            f=vd.Frame(tuple(Q(i-5,3) for i in range(13)))
            for s in (-2,0,1,3):
                pkt=vd.paid_diagram(w,f,s,bank,bank.epoch)
                self.assertEqual(pkt["recovered"]["states"],tuple(x%M for x in w.states))
                self.assertEqual(pkt["recovered"]["carries"],tuple(x%M for x in w.carries))
                pole=vd.paid_anchors(w,bank,bank.epoch,s)
                self.assertEqual(pole["endpoints"],pkt["recovered"]["states"])
                # The pole packet has only two signed numerator lanes, not states.
                self.assertEqual(len(pole["raw"]),2)
            with self.assertRaises(ValueError):
                vd.paid_anchors(w,bank,bank.epoch-1,1)
            with self.assertRaises(ValueError):
                vd.paid_diagram(w,vd.Frame.constant(12,Q(1,7)),1,bank,bank.epoch)
        # QC-02: paid anchor read + marked rank + real band recovers all carry.
        w=vd.actual_worldline(165,17)
        bank=vd.Bank(((5,1),(7,1),(11,1)))
        read=vd.paid_anchors(w,bank,bank.epoch,3)
        lift=recover_mark(165,27,17,bank,bank.residues(read["endpoints"][-1]))
        self.assertEqual((lift.word,lift.state,lift.carry),(w.diagram.word,167,1106233681))
        self.assertLess(w.states[1],165)
        bank=vd.Bank(((5,2),(7,2),(11,1)))
        w=vd.actual_worldline(27,10)
        self.assertEqual(vd.paid_anchors(w,bank,bank.epoch,2)["endpoints"],tuple(y%bank.modulus for y in w.states))
