"""Discriminating tests with integer/rational and independent matrix routes."""
import unittest
from fractions import Fraction as F
from math import gcd
import probe as p


def direct_source(N):
    u = F(0)
    for n in range(1,N+1):
        u = 16*u + F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
    return u


def direct_residue(f, q):
    return f.numerator*pow(f.denominator,-1,q)%q


def matmul(A,B,q):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%q
                       for j in range(2)) for i in range(2))


class Rigidity(unittest.TestCase):
    def test_primitive_projector_by_cyclotomic_coefficients(self):
        # For q=3^a, Phi_q(X)=X^(2M)+X^M+1. Remainder of
        # sum_t X^(t*d mod q) is q iff d=0; else zero.
        for a in range(1,5):
            q,M=3**a,3**(a-1)
            for d in range(q):
                c=[0]*q
                for t in range(q): c[t*d%q]+=1
                for j in range(q-1,2*M-1,-1):
                    c[j-M]-=c[j]
                    c[j-2*M]-=c[j]
                    c[j]=0
                self.assertEqual(c,[q if d==0 else 0]+[0]*(q-1))

    def test_transfer_matrix_and_unimodular_controls(self):
        for g in range(0,25):
            # A= [[0,g],[g,8]]; det = -g^2; characteristic.
            A=((0,g),(g,8))
            for i in range(2):
                for j in range(2):
                    self.assertEqual(sum(A[i][k]*A[k][j] for k in range(2)),
                                     8*A[i][j]+g*g*(i==j))
            self.assertEqual(abs(-g*g)==1,g==1)
        for g in (5,7,11,13):
            self.assertEqual(gcd(g*g,6),1)
            self.assertEqual((16+g*g)%8,1)
            self.assertEqual((16+g*g)%3,2)

    def test_ternary_norm_one_group_and_order_independent(self):
        # Multiplication by lambda directly in independent matrix form.
        for a in range(1,5):
            q,M=3**a,3**(a-1)
            I=((1,0),(0,1))
            A=((4,17),(1,4))
            B=I
            seen=set()
            for j in range(8*M):
                self.assertNotIn(B,seen)
                seen.add(B)
                self.assertEqual((B[0][0],B[1][0]),p.power(p.LAMBDA,j,q))
                B=matmul(B,A,q)
            self.assertEqual(B,I)
            principal={(x,y) for x in range(q) for y in range(q)
                       if x%3==1 and y%3==0 and (x*x-17*y*y)%q==1}
            self.assertEqual(principal,{p.power(p.LAMBDA,8*j,q) for j in range(M)})
            self.assertEqual(sum((x*x-17*y*y)%q==1 for x in range(q) for y in range(q)),4*M)

    def test_projective_order(self):
        for a in range(1,6):
            q,M=3**a,3**(a-1)
            A=p.ONE
            for j in range(1,4*M+1):
                A=p.mul(A,p.LAMBDA,q)
                self.assertEqual(A[1]==0,j==4*M)

    def test_binary_split_and_order(self):
        for k in range(3,13):
            q=2**k
            s=p.root2(k)
            self.assertEqual(s%8,1)
            self.assertEqual(s*s%q,17%q)
            self.assertEqual(p.root2(k+1)%q,s)
            # Independently enumerate all residues of the chosen branch
            self.assertEqual([x for x in range(1,q,8) if (x*x-17)%(2*q)==0],[s])
        for bits in range(1,10):
            q=2**(bits+5)
            eta=pow(4+p.root2(bits+5),8,q)
            self.assertEqual({pow(eta,j,q) for j in range(2**bits)},set(range(1,q,32)))

    def test_common_address_direct_source_and_decode(self):
        for N in range(1,65):
            r=p.oc.full_address(N)
            source=direct_source(N)
            self.assertEqual(p.zero_seed_binary(N,8),direct_residue(source,256))
            if r["active"]==0:
                self.assertNotEqual(source.denominator%3,0)
                continue
            a=r["active"]; q=3**a; M=3**(a-1)
            self.assertEqual(direct_residue(source*q,q),r["b"])
            row=p.birth_address(N,a,r["b"],r["orientation"],r["index"],8)
            eps=row["orientation"]
            mod2=row["binary_modulus"]
            eta2=pow(4+p.root2(13),8,mod2)
            self.assertEqual([j for j in range(256) if eps*pow(eta2,j,mod2)%mod2==row["binary_lift"]],
                             [direct_residue(source,256)])
            eta3=p.power(p.LAMBDA,8,q)
            self.assertEqual([j for j in range(M)
                              if tuple(eps*x%q for x in p.power(eta3,j,q))==row["ternary_lift"]],
                             [r["index"]])
            self.assertEqual(r["y"]%q,eps*r["b"]*pow(16,row["exponent"],q)%q)

    def test_crt_unique_and_refines(self):
        for bits in range(1,7):
            for a in range(1,5):
                m,n=2**bits,3**(a-1)
                self.assertEqual({p.crt(x,m,y,n) for x in range(m) for y in range(n)},
                                 set(range(m*n)))
                for x in (0,1,m-1):
                    for y in (0,n-1):
                        e=p.crt(x,m,y,n)
                        lowm=m//2
                        lown=max(1,n//3)
                        self.assertEqual(e%(lowm*lown),p.crt(x,lowm,y,lown))

    def test_without_eighth_power_incompatible_clock(self):
        # Exact native N=1: U_1=47/15 is odd. A raw lambda
        # exponent realizing epsilon * lambda^(8J) mod 3
        # must be 0 or 4 mod 8, hence even: impossible.
        r=p.oc.first_birth_record(1)
        self.assertEqual(r["N"],1)
        self.assertEqual(p.zero_seed_binary(1,1),1)
        target=(r["phase_orientation"]%3,0)
        self.assertTrue(all(j%2==0 for j in range(8)
                            if p.power(p.LAMBDA,j,3)==target))

    def test_energy_certificate(self):
        lo,hi=p.energy_bounds()
        self.assertLess(lo*lo+8*lo,1)
        self.assertGreater(hi*hi+8*hi,1)
        self.assertEqual(hi-lo,F(1,2**83))
        for M in (3,9,27,81):
            low,high=p.oc.energy_bracket(M)
            self.assertLess(high,-hi)  # finite binding stronger than limit
            r=(3+lo)/4  # rigorous LOWER bound for exp(-kappa)
            self.assertLess(-lo-low,2*r**M/(1-r**M))  # conservative upper difference
        # Non-square and mod 3 obstruction are exact, no float.
        self.assertNotIn(17,[i*i for i in range(6)])
        self.assertNotIn(17%3,[i*i%3 for i in range(3)])


if __name__=="__main__":
    unittest.main()
