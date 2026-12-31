import unittest
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from observational_succ.talisman_perfect_bridge import *
from observational_succ.talisman_entanglement import decode_address, lag_one, entropic_atlas
from observational_succ.talisman_riemann_zappa import native_atlas
from observational_succ.talisman_transcendence import odd_cofinal,conductor_tower

def shapes():
    return (Tree(1,()),Tree(2,((0,2,1,1),)),
            Tree(3,((0,0,1,3),(1,1,2,2))),
            Tree(4,((0,0,1,2),(0,1,2,3),(0,3,3,0))),
            Tree(4,((0,1,1,0),(1,2,2,1),(2,3,3,2))))

def cuts(tree):
    B=tree.boundary()
    for b in product((0,1),repeat=len(B)):
        yield tuple(i for i,x in enumerate(b) if x),tuple(v for v,x in zip(B,b) if x)

def brute(tree,region):
    B=tree.boundary()
    return min(sum(s[v]!=s[w] for v,i,w,j in tree.edges)+sum(s[v]!=int((v,i) in region) for v,i in B)
               for s in product((0,1),repeat=tree.nodes))

class PerfectBridgeTests(unittest.TestCase):
    def test_bijection_and_decoder(self):
        for deck in (Deck((3,)),Deck((9,)),*(eisenstein_deck(i) for i in (1,2,3))):
            elems=deck.elements()
            for i,j in combinations(range(4),2):
                seen=set()
                for s,t in product(elems,repeat=2):
                    p=affine_ports(deck,s,t);xy=(p[i],p[j]);seen.add(xy)
                    self.assertEqual(invert_ports(deck,i,j,*xy),(s,t))
                    if i:
                        self.assertEqual(recover(deck,i,j,*xy,-2),(s,p[6-i-j],-phase_exponent(deck,s,t,-2)%deck.moduli[0]))
                self.assertEqual(len(seen),deck.size**2)
    def test_logical_complementary(self):
        d=eisenstein_deck(3);rng=Random(9913);a=d.elements()
        for i,j in combinations((1,2,3),2):
            for _ in range(96):
                s,t,delta,chi=(rng.choice(a) for _ in range(4));p=affine_ports(d,s,t)
                op=logical_push(d,i,j,delta,chi);k=op['omitted']
                pp=affine_ports(d,d.add(s,delta),d.sub(t,d.scale(k-1,delta)))
                self.assertEqual((d.add(p[i],op['shift_i']),d.add(p[j],op['shift_j']),p[k]),(pp[i],pp[j],pp[k]))
                self.assertEqual((d.character(op['char_i'],p[i])+d.character(op['char_j'],p[j]))%1,d.character(chi,s))
    def test_ramification_weyl_full_dual(self):
        for ell in (1,2,3):
            d=eisenstein_deck(ell);a=d.elements();q,Q=d.moduli
            self.assertEqual(tuple(z for z in a if all(exterior(d,z,w)==0 for w in a)),radical(d))
            self.assertEqual(len(radical(d)),3 if ell%2 else 1)
            self.assertEqual(len({tuple(d.character(k,x) for k in a) for x in a}),d.size)
            for x,y,z in product(a,a,range(q)):
                b,f=exterior_weyl(d,y,z);c,g=exterior_weyl(d,x,b)
                v,h=exterior_weyl(d,d.add(x,y),z)
                self.assertEqual((c,(f+g-h)%q),(v,exterior(d,x,y)))
    def test_even_and_mutation(self):
        d=Deck((4,))
        self.assertEqual(len({(affine_ports(d,s,t)[1],affine_ports(d,s,t)[3]) for s,t in product(d.elements(),repeat=2)}),8)
        with self.assertRaises(ValueError):recover(d,1,3,(0,),(0,))
        with self.assertRaises(ValueError):tree_rows(d,Tree(1,()))
        with self.assertRaises(ValueError):Tree(3,((0,1,1,1),(0,1,2,1)))
        with self.assertRaises(ValueError):pad_statistics(Deck((3,)),{(3,):1})
    def test_biased_pad_and_dephasing(self):
        d=Deck((3,));u=pad_statistics(d,{x:1 for x in d.elements()})
        self.assertEqual((u['charge'],u['trace_distance'],u['half_cut_purity']),(1,0,F(1,9)))
        b=pad_statistics(d,{(0,):4,(1,):1,(2,):1})
        self.assertEqual((b['rank'],b['charge'],b['trace_distance'],b['half_cut_rank']),(3,F(3,2),F(1,3),9))
        p=pad_statistics(d,{(0,):9,(1,):16})
        f=recovery_fidelity(d,{(0,):F(3,5),(1,):F(4,5)},2)
        self.assertEqual(f,F(49,75));self.assertGreaterEqual(f,p['fidelity_lower'])
        self.assertEqual(recovery_fidelity(d,{(0,):F(3,5),(1,):F(4,5)},1),1)
        # Uniform computational mixture has identical 2-port marginals but
        # recovered ref/secret state is diagonal, overlap with Bell = 1/d.
        rows=tree_rows(d,Tree(1,()))
        for i,j in combinations(range(4),2):
            self.assertEqual(set(Counter((r[i],r[j]) for r in rows).values()),{1})
        coherent=phase_purity(rows,(0,),3);dephased_overlap=decoded_bell_witness(d,2,dephased=True)
        for i,j in combinations((1,2,3),2):
            self.assertEqual(decoded_bell_witness(d,-2,i=i,j=j),1)
            self.assertEqual(decoded_bell_witness(d,-2,i=i,j=j,dephased=True),F(1,3))
        self.assertEqual(coherent,F(1,3));self.assertEqual(dephased_overlap,F(1,3))
        self.assertLess(dephased_overlap,1)
    def test_tree_all_cuts_and_phase(self):
        d=Deck((3,))
        for tree in shapes():
            zero=tree_rows(d,tree);phase=tree_rows(d,tree,tuple((-1)**i*(i+1) for i in range(tree.nodes)))
            self.assertEqual(len(zero),d.size**(tree.nodes+1))
            one=[]
            for I,R in cuts(tree):
                k,_=tree_cut(tree,R);self.assertEqual(k,brute(tree,R))
                self.assertEqual(subgroup_rank(zero,I),d.size**k)
                if k==1:one.append(R)
                self.assertEqual(cut_orientation(tree,R)['cut'],k)
                if tree.nodes<=3 or sum(i*i for i in I)%17==0:
                    self.assertEqual(phase_purity(phase,I,3),F(1,d.size**k))
            B=tree.boundary();root,parents=entropy_one_tree(B,one,B[0])
            self.assertEqual(len(parents),len(B)-1+tree.nodes-1)
            # Independently cut each actual bond, then compare rooted clades.
            adj=tree.adjacency();expected={frozenset((b,)) for b in B if b!=B[0]}|{root}
            for v,i,w,j in tree.edges:
                seen={v};todo=[v]
                for a in todo:
                    for b,_,_ in adj[a]:
                        if (a,b)==(v,w) or b in seen:continue
                        seen.add(b);todo.append(b)
                C=frozenset(b for b in B if b[0] in seen)
                expected.add(frozenset(B)-C if B[0] in C else C)
            self.assertEqual(set(parents)|{root},expected)
    def test_ramified_tree_and_marks(self):
        d=eisenstein_deck(2);tree=shapes()[1]
        marked=tree_marked_rows(d,tree,(-1,2),tag=9,origin=32)
        self.assertEqual(len(marked),d.size**3)
        for clock,r in enumerate(marked.values()):
            self.assertEqual(decode_address(r['mark']),(9,32,clock))
            self.assertEqual(len(r['free']),3)
        rows={x:r['phase'] for x,r in marked.items()}
        for I,R in cuts(tree):
            if len(I)==3:self.assertEqual(phase_purity(rows,I,3),F(1,d.size**tree_cut(tree,R)[0]))
    def test_fixed_deck_conductor_obstruction(self):
        for ell in (2,3,4,5,6):
            d=eisenstein_deck(ell);q,Q=d.moduli
            birth,_,force=odd_cofinal(q);self.assertEqual(force.denominator%q,0)
            tower=conductor_tower(birth+12)
            from observational_succ.talisman_origin_rigidity import raw_word
            ws=[raw_word(t.n,t.D,t.scaled,16) for t in tower[birth:]]
            rail=[d.reduce(chiral_lift(w.D,w.remainder)) for w in ws]
            self.assertTrue(all(a==0 for a,b in rail))
            self.assertTrue(all(exterior(d,a,b)==0 for a,b in combinations(rail,2)))
            stats=pad_statistics(d,Counter(rail))
            self.assertGreaterEqual(stats['charge'],q)
            self.assertLessEqual(stats['fidelity_upper'],F(1,q))
    def test_native_lifts(self):
        n=native_atlas(6);d=eisenstein_deck(3)
        w=n.words
        p=[mark_deck(0,0,z.clock,z.D,z.D-z.remainder,3) for z in w]
        self.assertEqual(len({z['mark'] for z in p}),len(w))
        for z,m in zip(w,p):
            self.assertEqual(decode_address(m['mark']),(0,0,z.clock))
            self.assertEqual(m['smith'],(z.D,2*z.D-z.remainder))
        for i,j,k in n.raw.pairs:
            a,b=w[i-n.raw.start],w[j-n.raw.start]
            self.assertEqual(exterior(d,p[i-n.raw.start]['residue'],p[j-n.raw.start]['residue']),
                             (b.D*a.remainder-a.D*b.remainder)%d.moduli[0])
        E=entropic_atlas(n.raw.labels,n.raw.L,n.raw.M,n.raw.H,start=n.raw.start)
        self.assertEqual(E.long,n.raw.charges)
        for cell in E.cells:
            q=2**cell.depth
            stats=pad_statistics(Deck((q,)),Counter((x,) for x in cell.words))
            self.assertEqual(stats['charge'],cell.normalized_charge(cell.depth))
        t=lag_one(27,80)
        for i,x,P,H,C,B in t['frames']:
            D=C-B;self.assertEqual(D-B,P-H)
            self.assertEqual(mark_deck(1,27,i,B,B-D,3)['smith'],chiral_lift(B,D))

if __name__=='__main__':unittest.main()
