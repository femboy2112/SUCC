"""QC exact controls; the full 602^2 pair certificate is a separate probe."""
from fractions import Fraction as Q
from unittest import TestCase

from observational_succ import quartic_coercivity as qc
from observational_succ.crossing_suffix import survivors
from observational_succ.cucc import actual_word, word_seed
from observational_succ.klein_collatz import slope_triad


class QuarticCoercivityTests(TestCase):
    def test_geometry_and_occupation(self):
        for seed in (1,3,7,27,165,2**40-1,2**71+1):
            rows=qc.lifted_history(seed,24)
            for a,b in zip(rows,rows[1:]):
                self.assertEqual(b.altitude/a.altitude,Q(3,2**b.word[-1]))
                self.assertEqual(b.tilt-a.tilt,1/(3*a.altitude))
                self.assertEqual(a.tilt,1+Q(a.carry,3**len(a.word)*seed))
            ceiling=rows[-1].tilt+Q(1,100)
            count,cap,cost=qc.occupation_receipt(rows,ceiling,seed)
            self.assertLessEqual(count,cap)
            self.assertEqual(cost,rows[-1].tilt-1)
            with self.assertRaises(ValueError):
                qc.occupation_receipt(rows,rows[-1].tilt,seed)
        rows=qc.lifted_history(165,17)
        self.assertEqual((rows[-1].state,rows[-1].ticks,rows[-1].carry),(167,27,1106233681))
        self.assertLess(rows[1].state,165)
        self.assertGreater(rows[-1].tilt,qc.R)
        # A real source recovers into the band after a prior strict descent;
        # this is a negative control against claiming a least-source history.
        self.assertLess(rows[-1].state,qc.crossing_upper(165))
        with self.assertRaises(ValueError):
            qc.occupation_receipt(qc.lifted_history(3,2)+qc.lifted_history(5,2),100,3)

    def test_balanced_precision_and_actual_full_carry(self):
        for x in (1,3,165,10001,2**70+1,2**120+1):
            bank,r=qc.balanced_bank(x)
            H=(qc.crossing_upper(x)-x)//2
            self.assertGreater(bank.modulus,H)
            self.assertGreater(r**3,H)
            self.assertLessEqual((r-1)**3,H)
            self.assertLessEqual(bank.epoch,(25*r+3)//4)
            epoch,earliest=qc.earliest_triad(x)
            self.assertLessEqual(epoch,bank.epoch)
            self.assertGreater(earliest.modulus,H)
            self.assertGreater(512*epoch**3,5*H)
            if epoch>4:self.assertLessEqual(qc.deepest_triad(epoch-1).modulus,H)
            s=qc.seven_bank(x)
            self.assertGreater(s.modulus,H)
            for h in (0,H//2,H):
                y=x+2*h
                self.assertEqual(qc.recover_endpoint(x,bank,bank.residues(y)),y)
        bank,_=qc.balanced_bank(165)
        actual=qc.lifted_history(165,17)[-1]
        self.assertEqual(qc.recover_mark(165,27,17,bank,bank.residues(167)),actual)
        self.assertGreater(actual.carry,bank.modulus)
        with self.assertRaises(ValueError):
            qc.recover_mark(165,27,17,bank,bank.residues(169))
        with self.assertRaises(ValueError):
            qc.recover_endpoint(2**20+1,qc.Bank(((7,1),)),(0,))
        with self.assertRaises(ValueError):
            qc.recover_endpoint(165,bank,bank.residues(1001))
        # Odd endpoints alias at distance 2M, not M.
        b=qc.Bank(((7,1),))
        self.assertEqual(b.residues(101),b.residues(115))

    def test_paid_gamma_full_tape(self):
        rows=qc.lifted_history(165,17)
        bank,_=qc.balanced_bank(165)
        tape=tuple(r.state for r in rows)
        for s in (-2,0,1,3):
            result=qc.paid_gamma_roundtrip(bank,bank.epoch,tape,s)
            self.assertEqual(result,tuple(bank.residues(y) for y in tape))
            self.assertEqual(qc.recover_mark(165,27,17,bank,result[-1]),rows[-1])
        self.assertEqual(qc.paid_read(bank,bank.epoch,(-10**40,0,10**40)),
                         tuple(bank.residues(v) for v in (-10**40,0,10**40)))
        with self.assertRaises(ValueError):
            qc.paid_read(bank,bank.epoch-1,(167,))
        # Growing precision example, actual replay, not merely analytic births.
        b=qc.Bank(((5,2),(7,2),(11,1)))
        self.assertEqual(qc.paid_read(b,b.epoch,(123456789,)),(b.residues(123456789),))

    def test_rank_gate(self):
        self.assertEqual([qc.crossing_run_bound(j) for j in range(5)],
                         [(17,27),(17,27),(17,27),(111,176),None])
        self.assertLess(qc.GAP_GAIN**3,qc.R)
        self.assertGreater(qc.GAP_GAIN**4,qc.R)
        for j in range(4):
            first,m=qc.crossing_run_bound(j)
            found=[]
            # Independent integer exhaustive check, including nonnearest exponents.
            for i in range(1,first+1):
                for v in range(i,2*i+1):
                    g=Q(3**i,2**v)
                    if 1/qc.R<g<1/qc.GAP_GAIN**j:
                        found.append((i,v))
            self.assertEqual(found[0],(first,m))

    def test_pair_rejection_and_survival(self):
        S=sorted(survivors())
        A=S[0]
        W=A+A
        mark=qc.expanded(W)
        G=3**24;P=2**38
        r=mark.carry*pow(P,-1,G)%G
        competitor=qc.reverse_competitor(r,24)
        self.assertIsNotNone(competitor)
        self.assertGreaterEqual(Q(3**len(competitor),2**sum(competitor)),qc.R)
        # Real witnesses share the same endpoint but a cheaper source.
        x=word_seed(W)+2**80
        self.assertEqual(actual_word(x,24)[0],W)
        y=actual_word(x,24)[1]
        z=qc.inverse_word(y,competitor)
        self.assertLess(z,x)
        self.assertEqual(actual_word(z,len(competitor))[1],y)
        B=S[2];mark=qc.expanded(B+B)
        self.assertIsNone(qc.reverse_competitor(mark.carry*pow(P,-1,G)%G,24))
        # Independent small-depth forward support enumeration, not inverse recursion.
        for depth in range(1,7):
            eligible=set()
            def compositions(n,b):
                if n==0:
                    if b==0:yield ()
                else:
                    for v in range(1,b-n+2):
                        for rest in compositions(n-1,b-v):yield (v,)+rest
            for n in range(1,depth+1):
                for b in range(n,2*n+1):
                    if Q(3**n,2**b)<qc.R:continue
                    for w in compositions(n,b):
                        a,c,_,den=qc.expanded(w).matrix
                        d=c*pow(den,-1,a)%a
                        eligible.update(range(d,3**depth,a))
            self.assertEqual({r for r in range(3**depth) if qc.reverse_competitor(r,depth) is not None},eligible)

    def test_seven_and_repeat_debt(self):
        w=sorted(survivors())[2]
        self.assertEqual(slope_triad(19,12),(-1,1,-1))
        A,C,_,B=qc.expanded(w).matrix
        self.assertEqual(A*pow(B,-1,7)%7,4)
        self.assertEqual(qc._v(A**3-B**3,7),1)
        for z in range(7):
            a=qc.seam_gap(w,z)
            b=qc.seam_gap(w,a)
            c=qc.seam_gap(w,b)
            self.assertEqual(c,z)
        for j in (1,2,3,6,7,21,42,147):
            for x in (1,3,101,2**70+1):
                mark=qc.expanded(w*j)
                a,c,_,b=mark.matrix
                self.assertEqual(qc.repeated_gap_seam_depth(x,w,j),qc._v((a-b)*x+c,7))
        for repetitions in (1,2,3):
            wrep=w*repetitions
            x=word_seed(wrep)+2**90
            self.assertEqual(actual_word(x,len(wrep))[0],wrep)
            self.assertGreaterEqual(qc.repeat_debt(x,w),repetitions)
            self.assertGreaterEqual(qc.repeat_debt(x,w),1)
        self.assertIsNone(qc.repeat_debt(1,(2,)))
        self.assertEqual(qc.repeat_debt(3,(1,)),1)
        for seed in range(3,200,2):
            for word in ((1,),(2,),(1,2),(2,1),(3,2)):
                count=qc.repeat_debt(seed,word)
                self.assertIsNotNone(count)
                self.assertEqual(actual_word(seed,len(word)*count)[0],word*count)
                self.assertNotEqual(actual_word(seed,len(word)*(count+1))[0],word*(count+1))

    def test_progression_vs_literal(self):
        # Wide ceilings here are merely calibrated local controls, not ASC-F1.
        for x in (3,15,101):
            for w in ((1,), (1,2),(3,1),(1,1,2),(2,)):
                cuts=(0,len(w))
                for bank in (None,qc.Bank(((7,1),))):
                    res=None if bank is None else bank.residues(x)
                    prog=qc.block_candidates(x,w,cuts,bank,res,ceiling=Q(5))
                    got=list(range(prog.first,prog.last+1,prog.step)) if prog.count else []
                    want=[]
                    for y in range(x,5*x,2):
                        if bank is not None and bank.residues(y)!=res:continue
                        word,z=actual_word(y,len(w))
                        if word!=w or not x<=z<5*x:continue
                        if any(actual_word(y,j)[1]<x for j in range(len(w)+1)):continue
                        want.append(y)
                    self.assertEqual(got,want)
