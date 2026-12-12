from fractions import Fraction as Q
from itertools import product
import unittest
from observational_succ.cucc_vacuum import (
    force, raw_state, rail, unresolved, tail_bracket, rank_pieces, rank_map,
    prefix_decision, noise_moments, log_window, chi2_tent, joint_table,
    chi2_table, mutant_force, mutant_boundary,
)


def direct_force(n):
    s=8*n-7
    return Q(6,s*(s+3))+Q(4,s*(s+4))+Q(5,s*(s+5))


def sweep_chi2(z,b):
    # Independent method: integrate the conditional histogram over origin cells.
    cuts=sorted({Q(0),Q(1)} | {(Q(j,b)-x)%1 for x in z for j in range(b)})
    out=Q(0)
    for l,r in zip(cuts,cuts[1:]):
        counts=[0]*b
        for x in z:
            counts[int(b*((x+(l+r)/2)%1))]+=1
        out+=(r-l)*(Q(b*sum(c*c for c in counts),len(z)**2)-1)
    return out


class VacuumTests(unittest.TestCase):
    def test_literal_force_and_rails(self):
        U=Q(0)
        for n in range(1,129):
            r=force(n)
            self.assertEqual(r,direct_force(n))
            self.assertTrue(0<r<15 and r.denominator%2 and r.denominator>1)
            self.assertGreater(r,force(n+1))
            U=16*U+r
            self.assertEqual(U,raw_state(n))
            p=unresolved(n)
            self.assertEqual(p,tuple((16**(n-j)*force(j))%1 for j in range(1,n+1)))
            self.assertEqual(sum(p)%1,U%1)
            l,u=tail_bracket(n,n+8)
            self.assertLess(l,u)
            self.assertLessEqual(u,Q(1,(8*n+1)**2))

    def test_interval_exchange(self):
        for N in range(1,65):
            P=rank_pieces(force(n) for n in range(1,N+1))
            for inverse in (False,True):
                intervals=sorted((p.dest,p.end) if inverse else (p.lo,p.hi) for p in P)
                self.assertEqual(intervals[0][0],0); self.assertEqual(intervals[-1][1],1)
                self.assertTrue(all(a[1]==b[0] for a,b in zip(intervals,intervals[1:])))
            for p in P:
                for y in (p.lo,(p.lo+p.hi)/2):
                    z=rank_map(y,P)
                    self.assertEqual(rank_map(z,P,True),y)
                    self.assertEqual(z-y,p.dest-p.lo)
            s=raw_state(N)/16**N
            self.assertEqual(sum(p.hi-p.lo for p in P if p.fate=='accept'),s)
            self.assertEqual(P[-1].dest,s); self.assertEqual(P[-1].end,s+Q(1,16**N))
            # The finite exchange maps every earlier survivor interval to its I_n.
            for n in range(1,N+1):
                sub=[p for p in P if p.hi<=Q(1,16**n)]
                target=sorted((p.dest,p.end) for p in sub)
                self.assertEqual(target[0][0],raw_state(n)/16**n)
                self.assertEqual(target[-1][1]-target[0][0],Q(1,16**n))
                self.assertTrue(all(a[1]==b[0] for a,b in zip(target,target[1:])))

    def test_prefix_cells(self):
        for k in range(4):
            M=16**k
            intervals=[(Q(1,16**n),(1+force(n))/16**n) for n in range(1,k+1)]
            N=0; A=0; ps=[]
            for a in range(M):
                l,r=Q(a,M),Q(a+1,M)
                p=M*sum((max(Q(0),min(r,v)-max(l,u)) for u,v in intervals),Q())
                d=prefix_decision(k,a)
                expected=None if a==0 or 0<p<1 else bool(p)
                self.assertIs(d,expected)
                N+=d is None; A+=d is True
                if 0<p<1: ps.append(p)
            self.assertEqual(N,k+1)
            self.assertEqual(sorted(ps),sorted(unresolved(k)))
            self.assertEqual(A,sum(int(16**(k-n)*force(n)) for n in range(1,k+1)))
        # Larger-depth exact threshold receipts without enumerating the grid.
        for k in range(1,129):
            a=[int((1+force(n))*16**(k-n)) for n in range(1,k+1)]
            self.assertEqual(len(set(a)),k)
            self.assertTrue(all(prefix_decision(k,x) is None for x in [0]+a))

    def test_centered_noise(self):
        for k in range(1,25):
            t,_=tail_bracket(k,k+6); p=unresolved(k)+(t,)
            law=[Q(1)]
            for a in p:
                nxt=[Q(0)]*(len(law)+1)
                for j,c in enumerate(law): nxt[j]+=c*(1-a); nxt[j+1]+=c*a
                law=nxt
            m,v=noise_moments(k,t)
            self.assertEqual(sum(law),1)
            self.assertEqual(sum(j*x for j,x in enumerate(law)),m)
            self.assertEqual(sum((j-m)**2*x for j,x in enumerate(law)),v)
            self.assertEqual(m%1,(raw_state(k)+t)%1)
            self.assertTrue(all((j-m)%1==(-raw_state(k)-t)%1 for j,x in enumerate(law) if x))

    def test_log_window_noise(self):
        for B in (8,16,32,64,128,256,512):
            L=log_window(B)
            total=[Q(0)]*L
            for n in range(1,B+1):
                p=[rail(n,k) for k in range(B,B+L)]
                self.assertTrue(any(min(a,1-a)>=Q(1,32) for a in p))
                for j,a in enumerate(p): total[j]+=a*(1-a)
            self.assertGreaterEqual(sum(total),Q(B,64))
            self.assertGreaterEqual(max(total),Q(B,64*L))
            print('window',B,L,'max-old-variance',float(max(total)))

    def test_coupling_energy(self):
        fixtures=[(Q(0),),(Q(1,5),)*4,tuple(Q(j,16) for j in range(16)),
                  tuple(Q(j,7) for j in range(7)),(Q(1,19),Q(11,19),Q(7,13))]
        for B in (2,4,8,16,32):
            fixtures.append(tuple(raw_state(n)%1 for n in range(B,2*B)))
        for z,b in product(fixtures,(2,3,16)):
            E=chi2_tent(z,b)
            self.assertEqual(E,sweep_chi2(z,b)); self.assertGreaterEqual(E,0)
            for m in (b,2*b,4*b):
                T=joint_table(z,m,b)
                self.assertTrue(all(sum(row)==Q(1,m) for row in T))
                self.assertTrue(all(sum(col)==Q(1,b) for col in zip(*T)))
                self.assertGreaterEqual(E,chi2_table(T))
                self.assertLessEqual(E-chi2_table(T),Q(b*b,2*m))
        self.assertEqual(chi2_tent((Q(1,5),),16),15)
        self.assertEqual(chi2_tent(tuple(Q(j,16) for j in range(16)),16),0)

    def test_zero_seed_mutant(self):
        for N in range(1,25):
            a=mutant_boundary(N)
            self.assertLess(a,raw_state(N)/16**N+Q(1,16**N*(8*N+1)**2))
            U=Q(0)
            for n in range(1,4*N+1):
                r=mutant_force(n,N)
                self.assertTrue(0<r<15 and r.denominator%2==1 and r.denominator>1 and r>mutant_force(n+1,N))
                U=16*U+r
                if n<=N: self.assertEqual(r,force(n))
                t=16**n*a-U
                self.assertTrue(0<t<Q(1,(8*n+1)**2))
                if n>=N: self.assertEqual(t,Q(1,(8*n+8*N+9)**2))

    def test_invalid(self):
        with self.assertRaises(ValueError): force(0)
        with self.assertRaises(ValueError): rank_pieces([16])
        with self.assertRaises(ValueError): prefix_decision(2,256)
        with self.assertRaises(ValueError): chi2_tent([])


if __name__=='__main__': unittest.main()
