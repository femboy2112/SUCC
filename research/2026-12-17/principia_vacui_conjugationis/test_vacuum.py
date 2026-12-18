import unittest
from fractions import Fraction as F
from itertools import product
import probe as p

def inner(a,b):
    return sum(x*y for x,y in zip(a,b))/len(a)

def mean(a):
    return sum(a,F())/len(a)

class Vacuum(unittest.TestCase):
    def test_backward_seed_and_exact_zero_chronology(self):
        for b in (1,2,3,4,5,8,16,33,64,128,256,512):
            self.assertEqual(p.backwards_seed(b),0)
            self.assertEqual(p.oc.f2(0,b),0)
            mutated=sum((16**j*(p.cr.force(-j)+1)
                         for j in range((b+3)//4)),F())
            self.assertEqual(p.residue(mutated,b),p.residue(F(-1,15),b))
            self.assertNotEqual(p.residue(mutated,b),0)
        u=F()
        for N in range(1,65):
            u=16*u+p.cr.force(N)
            for b in (7,33,128,257):
                self.assertEqual(p.residue(u,b),p.oc.f2(N,b))
        # The extension at the preceding address -1 fixes 0 via r(0)=16/21.
        for b in (8,40,128):
            self.assertEqual(p.oc.f2(-1,b),p.residue(F(-1,21),b))

    def test_source_conductor_census_and_conjugacy(self):
        for b in range(1,9):
            q=2**b
            u=0; seen=[]
            for N in range(1,2*q+1):
                u=(16*u+p.oc.p2force(N,b))%q
                self.assertEqual(u,p.oc.f2(N,b))
                seen.append(u)
            self.assertEqual(seen[:q],seen[q:])
            self.assertEqual(set(seen[:q]),set(range(q)))
            for N in range(1,q+1):
                K,h=p.cr.step(N,"C"),p.cr.mark(N)[0]
                source=p.oc.f2(N,b+h)
                root=p.oc.invert_binary(p.oc.f2,source,b+h)
                self.assertEqual(root,N)
                self.assertEqual(p.oc.f2(p.cr.step(root,"C"),b),p.oc.f2(K,b))

    def test_native_even_birth_cylinders_for_whole_words(self):
        for m in range(1,4):
            for w in product(range(1,4),repeat=m):
                H=sum(w)
                x,_,_=p.cr.cylinders(w)
                n=(x+1)//2%2**H
                hits=[e for e in range(2**H) if p.oc.binary_birth(e,H)==n]
                self.assertEqual(len(hits),1)
                self.assertEqual(hits[0],p.oc.invert_binary(p.oc.binary_birth,n,H))
                row=p.birth_word(w)
                self.assertEqual(row["exponent_class"]%2**H,hits[0])
        # Actual small literal birth scans are independent of the modular
        # exponent construction used for the large-depth hostile family.
        for m in range(1,5):
            r=p.oc.first_birth_record(2*m)
            N=r["N"]; k=2*N-1
            w,_=p.cr.marked_walk(k,3)
            x,_,_=p.cr.cylinders(w)
            H=sum(w)
            self.assertEqual(k%2**(H+1),x)
            self.assertEqual(p.oc.binary_birth(m,H),N%2**H)
            self.assertEqual(p.residue(p.direct_clock(N),H),p.oc.f2(N,H))

    def test_transfer_mean_finite_relaxation_and_vacuum(self):
        for b in range(1,8):
            q=2**b
            f=[F((j*j+3*j)%11-5) for j in range(q)]
            L=p.transfer(f)
            self.assertEqual(mean(L),mean(f))
            self.assertEqual(L[:q//2],L[q//2:])
            cur=f
            for _ in range(b): cur=p.transfer(cur)
            self.assertEqual(cur,[mean(f)]*q)
            self.assertEqual(p.transfer([F(1)]*q),[F(1)]*q)
            # Exact adjoint branch law for every h<=b:
            for h in range(1,b+1):
                self.assertEqual(len({p.branch_inverse(y,h,b) for y in range(q)}),2**(b-h))

    def test_selected_pushforward_all_residues(self):
        for b in range(0,7):
            q=2**b
            for N in range(1,q+1):
                K,d,h=p.predict(N,b)
                density=[F(q if (x-N)%q==0 else 0) for x in range(q)]
                out=p.transfer(density)
                actual=[F(2**d if (y-K)%2**d==0 else 0) for y in range(q)]
                self.assertEqual(out,actual)
                self.assertEqual(inner(density,density)-inner(out,out),q-2**d)
                # conjugacy permutation in genuine steady/source clock
                perm=[p.oc.f2(y,max(1,b))%q for y in range(q)]
                v=[F(q if z==p.oc.f2(N,max(1,b))%q else 0) for z in range(q)]
                back=[v[z] for z in perm]
                self.assertEqual(back,density)

    def test_selected_pushforward_singular_cylinder(self):
        # The initial cylinder doesn't fix h, but all branches of
        # its entire tail map to Haar. Independent finite residue census.
        for b in range(1,7):
            q=2**b; N=pow(3,-1,q)
            k=p.cr.mark(N)[0]
            self.assertGreater(k,b)
            rho=[F(q if n==N else 0) for n in range(q)]
            self.assertEqual(p.transfer(rho),[F(1)]*q)

    def test_payload_gram_independent_interval_basis(self):
        samples=p.payloads([1,2,3,4,7,16,24,36])
        zs=list(samples.values())
        cuts=sorted({F(0),F(1)}|{(s*z+a)%1 for z in zs for s in p.du.E
                                for a in (F(0),F(1,2))})
        mid=[(x+y)/2 for x,y in zip(cuts,cuts[1:])]
        lengths=[y-x for x,y in zip(cuts,cuts[1:])]
        vectors=[p.interval_vector(z,mid) for z in zs]
        for i,j in product(range(len(zs)),repeat=2):
            self.assertEqual(p.gram(zs[i],zs[j]),
                             sum(w*x*y for w,x,y in zip(lengths,vectors[i],vectors[j])))

    def test_actual_selected_work_identity_independent_tensor(self):
        nodes=[16]
        for _ in range(6): nodes.append(p.cr.step(nodes[-1],"C"))
        Z=p.payloads(nodes)
        cuts=sorted({F(0),F(1)}|{(s*z+a)%1 for z in Z.values() for s in p.du.E
                                for a in (F(0),F(1,2))})
        mid=[(x+y)/2 for x,y in zip(cuts,cuts[1:])]
        lengths=[y-x for x,y in zip(cuts,cuts[1:])]
        B=6;q=2**B
        for N,K in zip(nodes,nodes[1:]):
            _,d,_=p.predict(N,B)
            row=p.one_step(N,B,B,Z[N],Z[K])
            X,Y=p.interval_vector(Z[N],mid),p.interval_vector(Z[K],mid)
            rho=[F(q if j==N%q else 0)-1 for j in range(q)]
            child=[F(q if j==K%q else 0)-1 for j in range(q)]
            L=p.transfer(rho)
            total=sum(
                w*mean([(b*y-a*x)**2 for a,b in zip(L,child)])
                for w,x,y in zip(lengths,X,Y))
            self.assertEqual(total,F(row["centered_innovation_sq"]))
            self.assertEqual(mean([r*r for r in rho])*p.gram(Z[N],Z[N]),F(row["E"]))
        row=p.selected_tape(1,8,1,True)[0]
        self.assertEqual((F(row["E"]),F(row["loss"]),F(row["acquired"])),
                         (F(765,4),F(144),F(144)))

    def test_history_signed_gram_and_native_du_mean(self):
        for B in (4,8,12):
            nodes=list(range(B,2*B)); Z=p.payloads(nodes)
            raw,corr,anchor=p.du.sew([p.cr.force(i) for i in range(1,2*B+1)])
            fold=p.du.folded(corr,B)
            native=p.du.tensor(fold)
            for cut in range(B+1):
                weights=[F(1,B)]*B
                self.assertEqual(p.mean_tensor(nodes,weights,cut,Z),native[cut])
                M=[p.matrix_at(nodes,4,weights,cut,t,Z) for t in range(5)]
                self.assertEqual(M[-1],(0,0,0))
                for a,b in zip(M,M[1:]):
                    x,y,z=(s-t for s,t in zip(a,b))
                    self.assertGreaterEqual(x,0); self.assertGreaterEqual(y,0)
                    self.assertGreaterEqual(x*y,z*z)

    def test_actual_historical_gram_against_direct_transfer(self):
        nodes=[4,5,6,7]; b=3;q=2**b;Z=p.payloads(nodes)
        weights=[F(1,len(nodes))]*len(nodes); cut=2
        rows=[[F(q if n%q==j else 0)-1 for j in range(q)] for n in nodes]
        for t in range(b+1):
            actual=tuple(sum(weights[i]*weights[j]*p.gram(Z[nodes[i]],Z[nodes[j]])*
                             inner(rows[i],rows[j]) for i in A for j in B)
                         for A,B in ((range(cut),range(cut)),
                                     (range(cut,len(nodes)),range(cut,len(nodes))),
                                     (range(cut),range(cut,len(nodes)))))
            self.assertEqual(actual,p.matrix_at(nodes,b,weights,cut,t,Z))
            rows=[p.transfer(r) for r in rows]

if __name__=="__main__":
    unittest.main()
