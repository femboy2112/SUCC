"""Prime-fiber memory, completion and same-tape adversarial calibrations."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log,lcm
import unittest

from observational_succ.duck_bbp import source_tail_budget
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture,charge
from observational_succ.talisman_extension import corrected_word,historical_conductor
from observational_succ.talisman_memory import (
    lag_deletion,chronology_key,chronology_labels,mixed_difference,
    completed_words,seam_threshold,fiber,memory_profile,digits,
    debruijn16,periodic_entry,entropy,
)


class MemoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.small=Overlap.replay((97,113))
        cls.o=Overlap.replay(certified_bank(2048))

    def test_uniform_lag_accounting_independent_rational_denominator(self):
        o=self.small; weights=(3,7)
        missing=lag_deletion(o,weights)
        self.assertEqual(missing[0],sum(weights))
        for n in range(o.start,o.end):
            for m in range(n+1,o.end+1):
                gap=F(o.scaled[m]-o.scaled[n],o.D)
                actual=sum(w for w,p in zip(weights,o.ports) if gap.denominator%p.p)
                self.assertEqual(missing[m-n],actual)

    def test_locator_and_forward_difference_cube(self):
        o=self.o; ports=chronology_key(o)
        self.assertGreaterEqual(lcm(*(p.order for p in ports)),o.N)
        labels=[chronology_labels(ports,n) for n in range(o.start,o.end+1)]
        self.assertEqual(len(set(labels)),o.N)
        self.assertLess(len({chronology_labels(ports[:1],n) for n in range(o.start,o.end+1)}),o.N)
        for lags in ((1,),(2,3),(1,4,7)):
            for n in range(o.start,o.start+15):
                direct,predicted=mixed_difference(o,n,lags)
                self.assertEqual(direct%o.Q,predicted)
                for p in o.ports:
                    active=all(h%p.order for h in lags)
                    self.assertEqual(direct%p.p!=0,active)
        with self.assertRaises(ValueError):
            mixed_difference(o,o.end,(1,))

    def test_self_restored_prime_charge_on_arbitrary_partition(self):
        o=self.small; weights=(3,7)
        labels=tuple((n%4,n%5==0) for n in range(o.start,o.end+1))
        f=fiber(o,labels,weights)
        missing=max(lag_deletion(o,weights)[1:]); W=sum(weights)
        for i,n in enumerate(range(o.start,o.end+1)):
            nh=0;ch=F(1)
            for j,m in enumerate(range(o.start,o.end+1)):
                if labels[i]!=labels[j]:continue
                nh+=1
                if m==n:continue
                gap=F(o.scaled[m]-o.scaled[n],o.D)
                ch+=F(sum(w for w,p in zip(weights,o.ports) if gap.denominator%p.p==0),W)
            self.assertEqual(f.count[i],nh)
            self.assertEqual(f.charge[i],ch)
            self.assertTrue((1-F(missing,W))*nh<=ch<=nh)
        singleton=fiber(o,tuple(range(o.N)),weights)
        self.assertEqual(singleton.count,(1,)*o.N)
        self.assertEqual(singleton.charge,(F(1),)*o.N)

    def test_one_endpoint_exact_words_all_carry_and_seam_mutation(self):
        o=self.small
        for d in (1,3,12):
            rec=completed_words(o,d)
            for i,n in enumerate(range(o.start,o.end+1)):
                self.assertEqual(rec.completed[i],corrected_word(o,n,d,16))
                self.assertEqual(rec.completed[i],(rec.raw[i]+rec.carry[i])%(16**d))
                c=rec.carry[i]
                self.assertTrue(c<16**d*source_tail_budget(n)+1)
                if c in (0,1):
                    r=seam_threshold(rec.raw[i],rec.completed[i],d,c)
                    for j in range(1,d+1):
                        a=rec.raw[i]//16**(d-j);b=rec.completed[i]//16**(d-j)
                        self.assertEqual(b,(a+int(r!=0 and j>=r))%16**j)
            for i in range(o.N-1):
                self.assertEqual(rec.completed[i]%16**(d-1),rec.completed[i+1]//16)
        self.assertEqual(seam_threshold(0x2fff,0x3000,4,1),1)
        self.assertEqual(seam_threshold(0x12ff,0x1300,4,1),2)
        self.assertEqual(seam_threshold(0xffff,0,4,1),1)
        self.assertEqual(seam_threshold(0x1234,0x1234,4,0),0)
        with self.assertRaises(ValueError):
            seam_threshold(0x2fff,0x3001,4,1)

    def test_exact_memory_cross_ratio_and_chain_decomposition(self):
        o=self.small;d=3;k=1;w=(3,7)
        rec=completed_words(o,d)
        p=memory_profile(o,rec.completed,d,k,w)
        self.assertAlmostEqual(p["Hd"],p["Hk"]+sum(p["innovation"]),places=12)
        self.assertAlmostEqual(d*log(16)-p["Hd"],k*log(16)-p["Hk"]+
                    sum(log(16)-v for v in p["local"])+sum(p["memory"]),places=12)
        ds=[digits(v,d) for v in rec.completed]
        for j in range(k,d):
            prior=Counter(r[:j] for r in ds); ext=Counter(r[:j+1] for r in ds)
            recent=Counter(r[j-k:j] for r in ds); rex=Counter(r[j-k:j+1] for r in ds)
            val=sum(log(float(F(ext[r[:j+1]]*recent[r[j-k:j]],
                              prior[r[:j]]*rex[r[j-k:j+1]]))) for r in ds)/o.N
            self.assertAlmostEqual(val,p["memory"][j-k],places=12)
            self.assertGreaterEqual(val,-1e-12)
        missing=max(lag_deletion(o,w)[1:]);W=sum(w)
        if missing<W:
            err=-log(1-missing/W)
            for a,b in zip(p["memory"],p["charged_memory"]):
                self.assertLessEqual(abs(a-b),2*err+1e-12)

    def test_extended_aperture_charge_bridge_and_shift_slope(self):
        o=self.o; weights=tuple(p.p.bit_length() for p in o.ports)
        W=sum(weights); missing=max(lag_deletion(o,weights)[1:])
        self.assertLess(missing,W)
        e=-log(1-missing/W)
        for M in (16,256,4096):
            c=charge(o,M,weights=weights)
            f=fiber(o,c.bins,weights)
            for i in range(o.N):
                self.assertEqual(f.charge[i],1+F(o.N,M)*c.charged(i))
            B=sum(log(1+float(c.charged(i))) for i in range(o.N))/o.N
            D=log(M)-entropy(c.bins)
            self.assertGreaterEqual(B+max(e,log(M/o.N))+1e-12,D)
            self.assertLessEqual(B,D+log(2)+1e-12)
        p=memory_profile(o,completed_words(o,6).completed,6,0,weights,charged=False)
        for j in range(6):
            for i in range(j):
                t=(j-i)/o.N
                g=t*log(16)-t*log(t)-(1-t)*log(1-t)
                self.assertLessEqual(p["innovation"][j],p["innovation"][i]+g+1e-12)

    def test_periodic_same_tape_local_uniform_but_remote_memory(self):
        o=self.o; d=12;k=1
        ce=periodic_entry(o,256,d,2)
        self.assertEqual(ce.D_entry,historical_conductor(o,o.start))
        self.assertNotEqual(ce.delta,0)
        self.assertEqual((ce.delta*ce.L_entry).denominator,1)
        self.assertEqual(ce.scaled[0]//o.D,o.row(o.start).winding)
        rec=completed_words(o,d,scaled=ce.scaled)
        ds=[digits(v,d) for v in rec.completed[:ce.starts]]
        for i,row in enumerate(ds):
            self.assertEqual(row,tuple(ce.period[(i+j)%len(ce.period)] for j in range(d)))
        self.assertEqual(len({r[:2] for r in ds}),16**2)
        self.assertEqual(len(set(ds)),16**2)
        for j in range(d-1):
            self.assertEqual(set(Counter(r[j:j+2] for r in ds).values()),{1})
        controlled=d*log(16)-2*log(16)
        self.assertAlmostEqual(d*log(16)-entropy(rec.completed[:ce.starts]),controlled,places=12)
        # The all-start remote-memory sum is lower bounded by the marked
        # controlled slice times its memory, minus the mixing-bit entropy.
        p=memory_profile(o,rec.completed,d,k,tuple(1 for _ in o.ports),charged=False)
        alpha=ce.starts/o.N
        self.assertGreaterEqual(sum(p["memory"])+1e-10,alpha*controlled-log(2))
        bad=list(ce.scaled);bad[1]+=o.Q
        with self.assertRaises(ValueError):
            completed_words(o,d,scaled=tuple(bad))

    def test_calibration_repeated_state_vs_full_small_debruijn(self):
        for e in (1,2):
            seq=debruijn16(e)
            self.assertEqual(len(seq),16**e)
            self.assertEqual(len({tuple(seq[(i+j)%len(seq)] for j in range(e)) for i in range(len(seq))}),16**e)
        o=self.small
        constant=memory_profile(o,(0,)*o.N,4,1,(1,1),charged=False)
        self.assertAlmostEqual(sum(constant["memory"]),0)
        with self.assertRaises(ValueError):
            fiber(o,(0,)*o.N,(0,1))


if __name__=="__main__":
    unittest.main()
