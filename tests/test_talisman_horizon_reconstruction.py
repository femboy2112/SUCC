import unittest
from collections import Counter
from dataclasses import replace
from fractions import Fraction as F
from itertools import product,combinations
from observational_succ.talisman_horizon_reconstruction import *
from observational_succ.talisman_riemann_zappa import native_atlas
from observational_succ.talisman_entanglement import decode_address,lag_one
from observational_succ.talisman_perfect_bridge import Tree,tree_rows,tree_cut,phase_purity

def cyclo(coeff):
    q=len(coeff);r=list(coeff)
    if q==1:return tuple(r)
    a=q//3
    for i in range(a):r[i]-=r[i+2*a];r[i+a]-=r[i+2*a];r[i+2*a]=0
    return tuple(r)

class HorizonTests(unittest.TestCase):
    def test_actual_raw_births_and_mutation(self):
        tower=conductor_tower(first_raw_birth(6))
        for k in range(7):
            n=first_raw_birth(k)
            self.assertEqual(vp(tower[n].D,3),k)
            if k:self.assertEqual(vp(tower[n-1].D,3),k-1)
        for n in range(1,len(tower)):
            b=birth(tower,n-1,n,_verified=True)
            old=ternary_component(b.left.D,b.left.scaled)[1]
            self.assertEqual(b.forward(old),ternary_component(b.right.D,b.right.scaled)[1])
        bad=list(tower);bad[2]=replace(bad[2],scaled=bad[2].scaled+1)
        with self.assertRaises(ValueError):birth(bad,0,2)

    def test_direct_exact_fourier(self):
        tower=conductor_tower(first_raw_birth(4))
        for a,b in ((0,1),(1,2),(2,7),(1,7),(7,11),(2,2),(0,11)):
            B=birth(tower,a,b)
            self.assertEqual(len({B.forward(x) for x in range(B.q)}),B.q)
            for k,j in product(range(B.q),range(B.Q)):
                # Direct rational-root polynomial of F_Q V F_q^dagger.
                pol=[0]*B.Q
                for x in range(B.q):pol[(j*B.forward(x)-k*x*B.ratio)%B.Q]+=1
                expected=[0]*B.Q
                prob,phase=exact_fourier_coefficient(B,k,j)
                if prob:expected[int(phase*B.Q)%B.Q]=B.q
                self.assertEqual(cyclo(pol),cyclo(expected))
                self.assertEqual(bool(prob),j in B.children(k))
                self.assertEqual(B.join(*B.split(j)),j)

    def test_composition_and_pad(self):
        for ell in range(6):
            P=birth_pad(ell);d=P['deck'];rows=P['rows']
            self.assertEqual(len(rows),d.size)
            self.assertEqual(P['total'].ratio,P['left'].ratio*P['right'].ratio)
            for r in rows:
                self.assertEqual(decode_address(r['mark']),(4,0,ell,r['character']))
                self.assertEqual(r['phase'],P['total'].phase(r['character']))
                self.assertEqual(r['probability'],F(1,d.size))
            self.assertEqual(pad_statistics(d,Counter(r['pad'] for r in rows))['charge'],1)
            self.assertEqual(set(r['pad'] for r in rows),set(d.elements()))
        P=birth_pad(3);D=P['deck'];mismatch=0
        for a,b in product(D.elements(),repeat=2):
            r=digit_add(P,a,b)
            mismatch+=r['output']!=D.add(a,b)
            self.assertEqual(r['character'],(r['operands'][0]+r['operands'][1])%D.size)
        self.assertGreater(mismatch,0) # non-split cyclic chart vs product-group addition
        with self.assertRaises(ValueError):birth_pad(3,conductor_tower(2))

    def test_perfect_from_native_pad(self):
        for ell in (1,2,3):
            P=birth_pad(ell);d=P['deck'];r=prepared_perfect_rows(P,-2)
            self.assertEqual(len(r),d.size**2)
            for i,j in combinations(range(4),2):
                self.assertEqual(len({(x[i],x[j]) for x in r}),d.size**2)
                for p,v in r.items():
                    self.assertEqual((v['source_phase']+v['inverse_phase'])%1,0)
                    if i:self.assertEqual(recover(d,i,j,p[i],p[j],-2)[0],p[0])
            self.assertEqual(sum(v['probability'] for v in r.values()),1)

    def test_refinement_and_carry_spectrum(self):
        for ell in range(4):
            D=eisenstein_deck(ell);E=eisenstein_deck(ell+1)
            L=layer_geometry(ell);groups={}
            fine=set()
            for s,t,u,v in product(D.elements(),D.elements(),range(3),range(3)):
                row,low,high,c=refine_ports(ell,s,t,u,v)
                fine.add(row);groups.setdefault(low,set()).add(high)
            self.assertEqual(len(fine),E.size**2)
            # Independent direct partial trace of coarse/fine pure support.
            # rho(low,low') is overlap/high normalization; square and sum.
            pur=F(sum(len(a&b)**2 for a in groups.values() for b in groups.values()),len(fine)**2)
            self.assertEqual(pur,L['purity'])
            self.assertEqual(len({frozenset(v) for v in groups.values()}),L['rank'])
            self.assertTrue(all(len(v)==9 for v in groups.values()))
        # Fixed tree, increasing deck dimension: same topology, capacity grows.
        T=Tree(2,((0,2,1,1),));B=T.boundary();I=(0,2,4)
        R=[B[i] for i in I];k=tree_cut(T,R)[0]
        for ell in (1,2):
            d=eisenstein_deck(ell)
            self.assertEqual(phase_purity(tree_rows(d,T),I,d.moduli[0]),F(1,d.size**k))

    def test_ping_pong_actual_branch_and_correction(self):
        for x in (1,3,27,703,10087):
            t=lag_one(x,80)
            for i,a in enumerate(t['letters'][:12]):
                for h in range(9):
                    r=masked_branch(t['states'][i],h,i,x)
                    self.assertEqual(r['X'],t['states'][i+1])
                    self.assertEqual(r['a'],a)
                    self.assertEqual(decode_address(r['mark']),(5,x,i,h))
            for e in t['edges']:
                R=e[-1]
                if not R:
                    with self.assertRaises(ValueError):correction_capacity(R,2,3)
                    continue
                v=bipolar_volume(R,4,5)
                self.assertEqual((v['inert_contrast'],v['ramified_contrast']),(e[14],-2*e[15]))
                self.assertEqual(v['inert_kernel'],4**min(abs(e[14]),4))
                self.assertEqual(v['ramified_kernel'],3**min(2*abs(e[15]),5))
                for p,v in ((2,e[14]),(3,-e[15])):
                    c=correction_capacity(R,p,3)
                    self.assertEqual(c['valuation'],v)
                    self.assertEqual(c['channel']['kernel'],p**min(abs(v),3))
                    self.assertEqual(c['channel']['image']*c['channel']['kernel'],p**3)
        for p in (2,3):
            for d in range(5):
                c=kernel_dilation(3,p,d)
                self.assertEqual(c['kernel'],p if p==3 and d else 1)
                self.assertEqual(len({(y,k) for _,y,k,_ in c['rows']}),p**d)

    def test_entropy_dynamics_exhaustive(self):
        for a,b in product(product(range(2),repeat=3),repeat=2):
            A=dict(enumerate(a));B=dict(enumerate(b))
            T=entropy_transport(A,B,2,((0,1),(1,0)))
            self.assertEqual(T['complete_current'],T['excluded_current']+T['remaining_current'])
            self.assertEqual(T['purities'][1]-T['purities'][0],F(T['mergers']-T['splits'],9))
            self.assertTrue(all((x+delta)%2==y for m,x,y,delta in T['update']))
        with self.assertRaises(ValueError):entropy_transport({0:0},{1:0},2)

    def test_native_rz_chronology(self):
        n=native_atlas(6)
        for completed in (False,True):
            S=native_report_step(n,completed=completed)
            self.assertEqual(len(S),n.raw.B//n.raw.L)
            self.assertEqual(sum(len(c['carries'])+1 for c in S),n.raw.B)
            for c in S:
                for r in c['carries']:
                    self.assertEqual(r['right'].quotient-16*r['left'].quotient,r['carry'])
                    self.assertEqual(decode_address(r['mark']),(0,0,r['left'].clock))
                self.assertEqual(c['transport']['complete_current'],c['transport']['excluded_current']+c['transport']['remaining_current'])

if __name__=='__main__':unittest.main()
