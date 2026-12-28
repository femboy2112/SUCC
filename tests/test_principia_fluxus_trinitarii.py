from fractions import Fraction as Q
from random import Random
from unittest import TestCase
from observational_succ import chronological_flux as cf
from observational_succ.virtual_diagrams import actual_worldline, WordDiagram, Frame, frame_charges
from observational_succ.ternary_charges import RailVertex
from observational_succ.quartic_coercivity import Bank
from observational_succ.cucc import Context


class FluxTests(TestCase):
    def test_selected_phase_and_exact_clock(self):
        for x in (1,3,5,7,27,165,2**50-1,2**70+1):
            for N in (0,1,5,32):
                w=actual_worldline(x,N)
                rows=cf.chronological_flux(w)
                d=cf.summary(w)
                self.assertEqual(d["odd"],sum(a%2 for a in w.diagram.word))
                self.assertEqual(d["reserve"],2*N-sum(w.diagram.word))
                self.assertEqual(d["reserve"],d["odd"]-2*d["k"])
                self.assertEqual(d["arrival"],(-d["odd"],d["even"]-d["odd"]))
                for r in rows:
                    self.assertEqual(r.y%3,2 if r.a%2 else 1)
                    self.assertEqual(r.a,1+r.even_sector+2*r.s+6*r.q)
                    self.assertEqual(r.parity_debt+r.slot_debt+r.shell_debt+r.mixed_debt,2**r.a-2)
                    self.assertGreaterEqual(r.shell_debt,126*r.q)
                    self.assertEqual(r.renewal,r.reserve_delta+r.fuel_out-r.fuel_in)
                self.assertEqual(d["expansion"],sum(frame_charges(w,Frame.constant(N,-1))[0]))
                self.assertEqual(d["seven_total"],2*d["ticks"]+cf.character7(w.states[-1])-cf.character7(x))
                self.assertGreaterEqual(d["expansion"],d["shell_weight"])
        # Departure multiple of 3 and receiver unit: boundary is nonzero.
        w=WordDiagram((1,)).bind(3)
        d=cf.summary(w)
        self.assertEqual(d["departure"],(1,0))
        self.assertEqual(d["arrival"],(-1,-1))
        self.assertEqual(d["odd"],1)

    def test_source_floor_and_local_debt(self):
        w=actual_worldline(27,32)
        self.assertGreaterEqual(min(w.states),27)
        p=cf.no_descent_budget(w,Q(2))
        self.assertEqual(p["reserve"],20)
        self.assertGreaterEqual(p["odd"],20)
        self.assertLess(p["expansion"],p["strict_cap"])
        self.assertLessEqual(cf.floor_envelope(w,27),Q(2)**20)
        with self.assertRaises(ValueError):
            cf.no_descent_budget(actual_worldline(165,17),Q(1051,1000))
        with self.assertRaises(ValueError):
            cf.no_descent_budget(w,Q(1))
        for y in (1,5,7,19):
            for k in (0,1,2,3,4,7,13):
                w=RailVertex(y,k).worldline
                r=cf.chronological_flux(w)[0]
                for H in (r.height/2,r.height,2*r.height):
                    p=cf.window_debt(w,H,1)
                    self.assertEqual(p["count"],int(r.q>=1 and H>=r.height))
                    self.assertLessEqual(p["count"],p["count_cap"])
                    self.assertLessEqual(p["debt"],p["debt_cap"])

    def test_free_rail_recharge_and_root(self):
        for k in (5,11,23,47):
            x=4*(2**(k+1)-1)//9-1
            w=WordDiagram((1,2)+(1,)*(k-1)).bind(x)
            d=cf.summary(w)
            self.assertEqual(w.states[2],2**k-1)
            self.assertEqual(d["odd"],k)
            self.assertEqual(d["reserve"],k)
            self.assertEqual(cf.chronological_flux(w)[1].renewal,k-1)
            self.assertTrue(min(w.states)>=x)
            self.assertLess(cf.no_descent_budget(w,Q(2))["expansion"],Q(2))
        for N in (1,10,50,100):
            root=actual_worldline(1,N)
            d=cf.summary(root)
            self.assertEqual((d["odd"],d["odd_weight"],d["reserve"]),(0,0,0))
            self.assertEqual(cf.positive_phase_certificate(root)["first_hit"],0)
            # Root has unbounded ordinary tilt/current; projected odd mass zero.
            self.assertGreater(d["ordinary"],0)
            if N>10:self.assertGreater(d["ordinary"],10)
            free=WordDiagram((1,)*N).bind(2**(N+1)-1)
            f=cf.summary(free)
            self.assertEqual(f["odd"],N)
            self.assertEqual(f["expansion"],0)
            self.assertLess(f["odd_weight"],Q(1,free.source))
            self.assertEqual(cf.positive_phase_certificate(free)["future_verdict"],"unresolved")

    def test_exact_tail_constants_and_scope(self):
        R=Q(1051,1000)
        a=cf.tail_certificate(0,R)
        self.assertEqual(a["ordinary"],R*16384/3)
        for l in (1,20,500):
            b=cf.tail_certificate(l,R)
            self.assertEqual(b["expansion"],a["expansion"]*Q(63,64)**l)
            self.assertEqual(b["renewal_variation"],b["expansion"]*(l+64+Q(3,2)))
        # Pure measured finite prefix: no injectivity conclusion.
        w=actual_worldline(27,40)
        for l in (0,3,8):
            d=cf.measured_tail(w,l)
            self.assertTrue(all(v>=0 for v in d.values()))
            self.assertLessEqual(d["shell_weight"],d["expansion"])
        with self.assertRaises(ValueError):cf.tail_certificate(-1,R)
        with self.assertRaises(ValueError):cf.floor_envelope(actual_worldline(7,6),3)

    def test_paid_decoder_and_mutations(self):
        bank=Bank(((5,1),(7,1),(11,1)))
        for x,N in ((7,0),(7,5),(27,32),(165,17),(2**70+1,20)):
            w=actual_worldline(x,N)
            for s in (-2,0,1,3):
                pkt=cf.paid_flux(w,Context(str(x),"run","odd steps"),bank,bank.epoch,s)
                r=pkt["recovered"]
                self.assertEqual(pkt["decoded"],w)
                self.assertEqual(pkt["raw"]["carries"],w.carries)
                self.assertEqual(cf.decode_shell_tape(x,N,sum(w.diagram.word),bank.modulus,
                    r.get("phase",()),r.get("s",()),r.get("q",())),w)
        # Rank-preserving permutation of shell slots is a wrong performed history.
        w=WordDiagram((1,4)).bind(3)
        rows=cf.chronological_flux(w)
        phase=tuple(r.phase for r in rows)
        slots=tuple(r.s for r in rows)
        qq=tuple(r.q for r in rows)
        with self.assertRaises(ValueError):
            cf.decode_shell_tape(w.source,2,5,385,phase,slots[::-1],qq)
        with self.assertRaises(ValueError):
            cf.decode_shell_tape(w.source,2,5,385,(0,phase[1]),slots,qq)
        with self.assertRaises(ValueError):
            cf.decode_shell_tape(w.source,2,5000,385,phase,slots,qq)
        with self.assertRaises(ValueError):
            cf.paid_flux(w,Context("3","run","odd"),bank,bank.epoch-1,1)
        # Paid prefix exact read resolves even very large unwrapped carry.
        r=RailVertex(5,64)
        w=r.worldline
        pkt=cf.paid_flux(w,Context(str(w.source),"run","odd"),bank,bank.epoch,2)
        self.assertEqual(pkt["decoded"],w)

    def test_first_passage_and_same_bank_alias(self):
        bank=Bank(((7,1),))
        # First reserve hit on 27 occurs strictly before descent.
        w=actual_worldline(27,32)
        rows=cf.chronological_flux(w)
        k=20
        i=next(i for i,r in enumerate(rows,1) if r.reserve==k)
        w=WordDiagram(w.diagram.word[:i]).bind(27)
        p=cf.paid_flux(w,Context("27","first passage","odd steps"),bank,bank.epoch,1,
                       first_reserve=k)
        self.assertEqual(p["decoded"],w)
        with self.assertRaises(ValueError):
            cf.paid_flux(w,Context("27","wrong passage","odd steps"),bank,bank.epoch,1,
                         first_reserve=k-1)
        worlds,lanes=cf.flux_alias(bank)
        self.assertNotEqual(worlds[0].source,worlds[1].source)
        self.assertEqual(worlds[0].carries[-1]%7,worlds[1].carries[-1]%7)
        for a in worlds:
            with self.assertRaises(ValueError):
                cf.decode_shell_tape(a.source,2,sum(a.diagram.word),7,*lanes)
        # Actual strict advantage of first-passage rank bound over generic V-N.
        w=actual_worldline(10087,57)
        bank5=Bank(((5,1),))
        ctx=Context("10087","first passage advantage","odd steps")
        self.assertIsNone(cf.paid_flux(w,ctx,bank5,bank5.epoch,1)["decoded"])
        self.assertEqual(cf.paid_flux(w,ctx,bank5,bank5.epoch,1,first_reserve=26)["decoded"],w)
