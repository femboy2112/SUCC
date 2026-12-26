import sys,unittest
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path

P=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_emissionis_spectralis"
sys.path.insert(0,str(P))
import emission as E

class SpectralEmission(unittest.TestCase):
    def test_prony_static(self):
        mu=E.moments(E.LANES,12)
        self.assertEqual(mu[:8],(0,-15,-89,-465,-2429,-12945,-70469,-390825))
        a,p=E.prony(mu,4,8)
        self.assertEqual(a,E.LANES)
        self.assertEqual(p,(120,-194,89,-16,1))
        with self.assertRaises(ValueError):
            E.prony(mu[:-1]+(mu[-1]+1,),4,8)

    def test_rational_heldout(self):
        samples=[(8*n,E.DUCK.forcing(n+1)) for n in range(12)]
        a,p,d=E.fit_neutral(samples,4,8)
        self.assertEqual(a,E.LANES)
        self.assertEqual(p,(376,151,15))
        self.assertEqual(d,(120,194,89,16,1))
        self.assertEqual(E.resolvent(a,F(13,7)),E.static_source(F(13,7)))
        with self.assertRaises(ValueError):
            E.fit_neutral(samples[:-1]+[(88,samples[-1][1]+F(1,10**6))],4,8)

    def test_matured_emission(self):
        for N in (1,2,3,5):
            atoms=E.prefix_atoms(N)
            a,p=E.prony(E.moments(atoms,8*N+3),4*N,8*N)
            self.assertEqual(a,atoms)
            self.assertEqual(E.resolvent(a),E.DUCK.lifted_orbit(N))
            self.assertEqual(sum(c for d,c in a),0)

    def test_native_period_endpoint(self):
        for N in (1,2,7,16):
            for z in (F(0),F(2,3),F(27,2)):
                self.assertEqual(E.resolvent(E.prefix_atoms(N),z),16**(N-1)*E.period_partial(z,N))
                for L in (1,5,17):
                    self.assertEqual(
                        E.period_partial(z,N+L)-E.Q**N*E.tail_shifted_partial(z,N,L),
                        E.period_partial(z,N))
                self.assertEqual(E.period_partial(z,N)-E.Q*E.period_partial(z+8,N),
                                 E.static_source(z)-E.Q**N*E.static_source(z+8*N))

    def test_scalar_period_alias(self):
        # Independent exact rational check of the zero-period dlog term.
        for t in (F(0),F(1,17),F(3,8),F(7,12),F(1)):
            D=1-t**8/16
            N=(t*t+2)*(t*t-4*t+2)*(t*t+2*t+2)
            dlog=(-2*t/(2-t*t))-(2*t-2)/(t*t-2*t+2)
            self.assertEqual(N/D,8*dlog)
        self.assertEqual([(2-t*t)/(t*t-2*t+2) for t in (F(0),F(1))],[1,1])
        self.assertEqual((1+2)*(1-4+2)*(1+2+2),-15)

    def test_seed_firewall(self):
        for n in range(1,20):
            a=E.resolvent(E.prefix_atoms(n))
            b=a+F(16**n,3)
            self.assertNotEqual(a%1,b%1)
            self.assertEqual((b-a)%1,F(1,3))
            self.assertEqual(b-F(16**n,3),a)

    def test_exact_cayley_resolvent_and_jets(self):
        for a in (E.LANES,E.prefix_atoms(3),((2,F(1,7)),)):
            for t in (F(-3,7),F(-1,23),F(1,19),F(1),F(17,5)):
                self.assertEqual(E.emitted_germ(a,t),E.germ_resolvent(a,t))
            self.assertEqual(E.emitted_germ(a,0),(0,0))
        self.assertEqual(tuple(E.jet(E.LANES,k) for k in range(4)),
                         ((0,0),(0,-30),(356,0),(0,5580)))

    def test_paired_canonical_projectors(self):
        weights=tuple(a for a,c in E.LANES)
        v=((1,2,3,4),(5,6,7,8))
        self.assertEqual(E.paired_J(E.paired_J(v)),tuple(tuple(-x for x in r) for r in v))
        self.assertEqual(E.paired_K(weights,E.paired_K(weights,v)),
                         tuple(tuple(-4*a*a*x for a,x in zip(weights,w)) for w in v))
        parts=[E.emission_projector(weights,a,v) for a in weights]
        self.assertEqual(tuple(tuple(sum(w[k][i] for w in parts) for i in range(4)) for k in range(2)),v)
        for a,w in zip(weights,parts):
            for b in weights:
                self.assertEqual(E.emission_projector(weights,b,w),
                                 w if a==b else ((0,)*4,(0,)*4))
            self.assertEqual(E.emission_projector(weights,a,E.paired_J(v)),E.paired_J(w))
        with self.assertRaises(ValueError):
            E.emission_projector((1,1,5,6),1,v)

    def test_crt_and_carry(self):
        for N in (1,5,31,96):
            rows=E.prefix_journal(N)
            self.assertEqual(sum(map(E.validate_lane,rows)),E.DUCK.lifted_orbit(N))
            for row in rows:
                n,a=row["n"],row["offset"]
                native=E.CRT.twist_lane(n,a,row["age"])
                self.assertEqual(row["birth"],native["birth"])
                self.assertEqual(row["transport"],native["transport"])
            # Birth lanes' two half-turns sum to an integer, aged lanes vanish.
            for n in range(N):
                group=rows[4*n:4*n+4]
                self.assertEqual(sum(F(r["birth"]["r2"],r["birth"]["two"]) for r in group),1)
                self.assertEqual(sum(F(r["transport"]["r2"],r["transport"]["two"]) for r in group),
                                 1 if n==N-1 else 0)
        for row in E.actual_steps(96):
            self.assertEqual(row["raw_after"],E.DUCK.lifted_orbit(row["n"]+1))
            self.assertEqual(row["raw_before"],(row["raw_after"]-row["force"])/16)
            self.assertEqual(row["phase_after"],E.DUCK.forced_orbit(row["n"]+1))
            self.assertEqual(row["deck_after"],16*row["deck_before"]+row["carry"])

    def test_crt_mutations(self):
        r=E.lane_record(31,4,48)
        for key in ("n","offset","endpoint","coefficient","age","denominator"):
            m=deepcopy(r);m[key]+=1
            with self.assertRaises(ValueError):E.validate_lane(m)
        m=deepcopy(r);m["transport"]["deck"]+=1
        with self.assertRaises(ValueError):E.validate_lane(m)
        m=deepcopy(r);m["clock_address"]=(96,0,0)
        with self.assertRaises(ValueError):E.validate_lane(m)

    def test_clock_aperture_and_alias(self):
        marks={(n,a):E.address(n,a) for n in range(96) for a,c in E.LANES}
        self.assertEqual(len(set(marks.values())),len(marks))
        for pair,mark in marks.items(): self.assertEqual(E.recover_address(*mark),pair)
        self.assertEqual((8*0+1)%24,(8*3+1)%24)
        self.assertNotEqual(E.address(0,1),E.address(3,1))

    def test_gamma_semigroup_and_commutators(self):
        for a,c in E.LANES:
            v=tuple(F(c,8*n+a) for n in range(19))
            for s in (F(-2),F(-3,2),F(),F(1,2),F(1),F(3,2),F(3)):
                for q in (F(1,16),F(2,7)):
                    w=E.gamma(s,q,v)
                    self.assertEqual(E.gamma(-s,q,w),v)
                    self.assertEqual(E.gamma(F(2,3),q,w),E.gamma(s+F(2,3),q,v))
                    self.assertEqual(E.commutator(s,q,v,a),E.commutator_rhs(s,q,v))
                    self.assertEqual(E.double_commutator(s,q,v,a),E.double_rhs(s,q,v))
        v=(F(1),F(),F())
        self.assertNotEqual(E.commutator(1,E.Q,v,1),(0,0,0))

    def test_neutral_not_marginal_null(self):
        c=tuple(c for a,c in E.LANES)
        self.assertEqual(sum(c),0)
        # The full-journal graph is a star with four unique left marks:
        # each left marginal is its own edge weight. No circulation.
        self.assertNotEqual(c,(0,0,0,0))
        # Neutral projections are not an orthogonal basis: distinct inner product -1/4.
        p=[tuple(F(i==j)-F(1,4) for i in range(4)) for j in range(4)]
        self.assertEqual(sum(a*b for a,b in zip(p[0],p[1])),-F(1,4))
        self.assertEqual(E.green_energy(E.LANES),F(199,32))

    def test_emission_product(self):
        tape,folded=E.marked_convolution(E.LANES,E.LANES)
        self.assertEqual(len(tape),16)
        self.assertEqual(E.moments(folded,3),(0,0,450))
        self.assertEqual(E.jet(folded,2),(-1800,0))
        for k in range(12):
            self.assertEqual(E.convolution_moment(E.LANES,E.LANES,k),E.moments(folded,k+1)[-1])
        self.assertEqual([r["weight"] for r in tape if r["degree"]==10],[2,1,2])
        self.assertEqual(dict(folded)[10],5)
        # Total exponent cannot recover which ordered parent marks produced it.
        self.assertEqual(len([r for r in tape if r["degree"]==10]),3)

    def test_real_twin_enrichment(self):
        t=E.twin_enrichment(48,24)
        self.assertEqual(len(t["ports"]),96)
        self.assertEqual(len(t["ledger"]),48)
        self.assertEqual(len(t["vertices"]),49)
        for r in t["ports"]:
            old,f=r["forward"];new,f2=r["reciprocal"]
            self.assertEqual(f,f2)
            self.assertEqual(new,16*old+f)
            self.assertEqual(old,(new-f)/16)
        # Clock-only eigenvalues degenerate across actual P/Q ports.
        self.assertEqual(t["ports"][0]["frequency"],t["ports"][1]["frequency"])
        self.assertNotEqual(t["ports"][0]["rail"],t["ports"][1]["rail"])

if __name__=="__main__":
    unittest.main()
