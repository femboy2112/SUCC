import unittest
from fractions import Fraction as F
import probe as p

class Coherence(unittest.TestCase):
    def test_signed_quarter_phase_oracle(self):
        rows=[(1,10,0,1),(2,11,0,1),(3,12,0,1)]
        vals={1:F(0),2:F(1,4),3:F(1,2),10:F(1,4),11:F(0),12:F(3,4)}
        # Direct Gaussian-integer amplitudes, exact for quarters.
        z=lambda q:[1,1j,-1,-1j][int(4*(q%1))]
        d=[z(vals[M])-z(vals[N]) for N,M,_,_ in rows]
        pol=p.og.raw_polynomial([vals[r[j]] for j in (0,1) for r in rows],
                                   [-1]*3+[1]*3,1)
        self.assertEqual(sum(k*int(z(q).real if isinstance(z(q),complex) else z(q)) for q,k in pol.items()),
                         F(int(sum(d).real**2+sum(d).imag**2),36))
        self.assertEqual(sum(k*int(z(q).imag) for q,k in pol.items()),0)
        self.assertNotEqual(sum(d),sum(map(abs,d)))

    def test_exact_fejer_expansion(self):
        d=[2+0j, -1+1j, 0j, 1-1j, -2j]
        B=len(d)
        for L in range(1,B+1):
            x={i:v for i,v in enumerate(d)}
            windows=[sum(x.get(j+k,0) for k in range(L))
                        for j in range(1-L,B)]
            C=[sum(d[i+h]*d[i].conjugate() for i in range(B-h))
                        for h in range(L)]
            sq=lambda z: z.real**2+z.imag**2
            exact=sum(sq(y) for y in windows)
            expanded=L*C[0].real+2*sum((L-h)*C[h].real for h in range(1,L))
            self.assertEqual(exact,expanded)
            self.assertLessEqual(L*L*sq(sum(d)),(B+L-1)*exact)

    def test_periodic_control_all_prefix_rotations(self):
        for p0 in (1,3,16):
            for n0 in range(1,9):
                xi=p.periodic_target(0,p0,n0)
                for n in range(p0+1,p0+17):
                    x=(16**(n-1)*xi)%1
                    if (n-n0)%8==0:
                        self.assertTrue(F(1,2)<x<F(1,2)+F(1,10**8))
                    else:
                        self.assertLess(x,F(1,31))

    def test_actual_receipt(self):
        r=p.receipt()
        self.assertEqual(len(r["lag_cases"]),30)
        self.assertEqual(len(r["mutation"]["controls"]),3)
        self.assertTrue(all(t["score_above_half"] for t in r["mutation"]["controls"]))
        self.assertTrue(any(t["rigorous_radius_may_exceed_trivial"] for t in r["lag_cases"]))

if __name__=="__main__":
    unittest.main()
