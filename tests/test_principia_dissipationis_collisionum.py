"""Exact return rotor cribs, carry-list and authentic separation checks."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"


def load(name):
    spec=importlib.util.spec_from_file_location(name,P/(name+".py"))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


DC=load("dissipationis_probe")
TG=DC.TG
TA=load("transductionis_probe")


class TestDissipationis(unittest.TestCase):
    def test_dc01_native_symbol_and_rotor(self):
        N=192
        U=TA.exact_states(N)
        Q=DC.raw_digits(N)
        floors=[u.__floor__() for u in U]
        actual=[TA.selected_prefix(n,U[n])[0] for n in range(N+1)]
        eps=[a-f for a,f in zip(actual,floors)]
        for n,q in enumerate(Q):
            self.assertEqual(q,floors[n+1]-16*floors[n])
            self.assertEqual(q,actual[n+1]-16*actual[n]+16*eps[n]-eps[n+1])
            self.assertEqual(q==16,eps[n]==1 and eps[n+1]==0)
        self.assertEqual(DC.transcript(Q,2,17),
                         tuple((Q[j+1]-Q[j])%17 for j in range(N-1)))
        self.assertEqual(DC.transcript(Q,2,15),
                         tuple((Q[j+1]+Q[j])%15 for j in range(N-1)))

    def test_dc01_prime17_gauge(self):
        q=(0,16,2,15,8,3,1,0)
        R=DC.transcript(q,2,17)
        lifts=DC.crib17(R)
        self.assertEqual(len(lifts),17)
        self.assertIn(q,lifts)
        for t in lifts:
            self.assertEqual(DC.transcript(t,2,17),R)
            self.assertEqual(len({(x-y)%17 for x,y in zip(t,q)}),1)

    def test_dc02_exhaustive_three_symbol_crib(self):
        groups=defaultdict(set)
        for w in product(range(17),repeat=3):
            groups[DC.transcript(w,2,255)].add(w)
        self.assertLessEqual(max(map(len,groups.values())),3)
        for R,expected in groups.items():
            self.assertEqual(set(DC.crib255(R)),expected)
        self.assertEqual(DC.crib255((0,100)),())
        # Two actual extremes are the only merged pair.
        actual=defaultdict(list)
        for w in product(range(16),repeat=3):
            actual[DC.transcript(w,2,255)].append(w)
        self.assertEqual([set(v) for v in actual.values() if len(v)>1],
                         [{(0,0,0),(15,15,15)}])

    def test_dc02_native_long_crib(self):
        q=DC.raw_digits(256)
        R=DC.transcript(q,2,255)
        self.assertIn(tuple(q),DC.crib255(R))
        self.assertLessEqual(len(DC.crib255(R)),3)
        d=7; M=43
        Rp=DC.transcript(q,d,M)
        self.assertEqual(DC.continuation(q[:d-1],Rp,d,M),tuple(q))
        # Deliberate invalid raw symbol in next position.
        prefix=tuple([0]*(d-1))
        self.assertIsNone(DC.continuation(prefix,(17,),d,M))

    def test_dc02_coprime_prime_crib_and_non_coprime_mutation(self):
        # Period d/e graph connectivity is an exact structural check.
        for d,e in ((2,3),(7,11),(7,13),(8,9)):
            T=d+e-1
            reached={0}
            while True:
                nxt=reached|{x+s for x in reached for s in (-d,d,-e,e) if 0<=x+s<T}
                if nxt==reached:
                    break
                reached=nxt
            self.assertEqual(len(reached),T)
        q=tuple(n%9 for n in range(30))
        t=tuple(x+5 for x in q)
        for d in (7,11):
            M=(16**d-1)//15
            self.assertEqual(DC.transcript(q,d,M),DC.transcript(t,d,M))
        # Single even-period crib does not imply constant integral difference.
        q=(1,0)*12
        t=(0,16)*12
        for d in (2,4):
            M=16**d-1
            self.assertEqual(DC.transcript(q,d,M),DC.transcript(t,d,M))
        self.assertEqual({x-y for x,y in zip(q,t)},{1,-16})

    def test_dc03_periodic_localization_and_actual_certificate(self):
        # Exact artificial periodic difference tail; no floating comparisons.
        for d,c in ((2,(1,-16)),(2,(15,15)),(7,(2,)*7)):
            A=sum(16**(d-1-j)*v for j,v in enumerate(c))
            for T in (d,d+1,d+4):
                trunc=sum((F(c[j%d],16**(j+1)) for j in range(T)),F(0))
                self.assertLessEqual(abs(trunc-F(A,16**d-1)),F(16,15*16**T))
        for d,M,Q in ((2,255,1),(7,(16**7-1)//15,15)):
            N=128
            cert=DC.separation(N,8,Q,d)
            T=cert["certified_T"]
            self.assertLess(F(4*Q,16**T),F(1,2**cert["dyadic_lower_exponent"]))
            q=DC.raw_digits(N+T)
            self.assertEqual(DC.overlap_rows(q,N,d,M,T)[-1]["off_diagonal_pairs"],0)

    def test_dc03_certified_phase_brackets_independent(self):
        N=100
        U=TA.exact_states(N-1)
        dyad=list(DC.phase_dyadic_intervals(N,8))
        for lo,hi,n in DC.phase_intervals(N,8):
            A,_=TA.selected_prefix(n,U[n])
            tail=sum((TA.r(n+j)/16**j for j in range(1,9)),F(0))
            self.assertEqual(lo,U[n]+tail-A)
            self.assertGreater(hi,lo)
            self.assertEqual(hi-lo,F(1,16**8*(8*(n+8)+1)**2))
            dl,dh,j=dyad[n]
            self.assertEqual(j,n)
            self.assertLessEqual(F(dl,2**64),lo)
            self.assertGreaterEqual(F(dh,2**64),hi)

    def test_dc04_late_carry_list(self):
        for B,T in ((1,8),(100,8),(10000,12),(10**20,12)):
            J,A=DC.carry_list(B,T)
            if T>12: continue
            cnt=sum(sum(bits[i]!=bits[i-1] for i in range(1,len(bits)))<=J
                    for bits in product((0,1),repeat=T+1))
            self.assertEqual(cnt,A)
        # Legal hand-constructed activation/deactivation sequence,
        # alternating with long inactive intervals, not a literal BBP seed.
        B=10**12; T=1000
        J,_=DC.carry_list(B,T)
        eps=[int(j%100 in (1,2,3,4)) for j in range(T+1)]
        self.assertLessEqual(sum(a!=b for a,b in zip(eps,eps[1:])),J)

    def test_dc04_joint_collision_multiplicity(self):
        # Raw word, completed word and bit path all retained.
        N=200; T=4
        samples=[]
        for n in range(N):
            # Dense persistent bits plus rare activation/deactivation
            # choices; construct legal raw digits at all transitions.
            bit=(1,)*5 if n%3==0 else (0,)*5
            if n%3==0:
                a=(0,)*T
            else:
                a=tuple((n+j)%16 for j in range(T))
            q=tuple(a[j]+16*bit[j]-bit[j+1] for j in range(T))
            R=DC.transcript(q,2,255)
            z=tuple(x%16 for x in q)
            samples.append((a,R,z))
        W,R,Z=zip(*samples)
        _,A=DC.carry_list(100,T)
        cw,cr,cz=map(TG.collision,(W,R,Z))
        self.assertLessEqual(cw,A*cr)
        self.assertLessEqual(cr,3*A*cw)
        self.assertLessEqual(cw,A*cz)
        self.assertLessEqual(cz,A*cw)

    def test_dc05_native_temporal_collision_budget(self):
        N=512; T=8
        z=[q%16 for q in DC.raw_digits(N+T)]
        rows=DC.temporal_rows(z,N,T)
        self.assertTrue(all(F(row["conditional_excess"])>=0 for row in rows))
        self.assertEqual(prod(1+F(row["conditional_excess"]) for row in rows),
                         F(rows[-1]["16_power_C"]))
        self.assertEqual(F(rows[-1]["C"]),TG.collision([tuple(z[n:n+T]) for n in range(N)]))
        self.assertGreaterEqual(F(rows[-1]["C"]),F(1,N))

    def test_dc05_hostile_constant_and_sparse_paths(self):
        for q in ([1]*128,[int(n in (1,2,6,24,120)) for n in range(128)]):
            rows=DC.overlap_rows(q,100,2,255,5)
            self.assertGreater(F(rows[-1]["C"]),F(1,4))
        # Perfectly uniform raw 2-word sample in a synthetic ensemble:
        # full return word merges only the two extremes.
        vals=[(16*a+b)%255 for a,b in product(range(16),repeat=2)]
        self.assertEqual(TG.collision(vals),F(256+2,256**2))

if __name__=="__main__":
    unittest.main()
