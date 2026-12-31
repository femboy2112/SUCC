"""Standalone exact audit; use --parent for the pinned CSU probe."""
import argparse
import importlib.util
import itertools
import json
from pathlib import Path
import random
import sys
import unittest
from transfer import *

PARENT=None

class TransferTest(unittest.TestCase):
    def test_tapes_and_max_rails(self):
        rng=random.Random(771122)
        for n in list(range(3,16384,2))+[rng.getrandbits(256)|3 for _ in range(384)]:
            w,end=max_rail(n)
            a=w.letters[0]; z=n; r=0
            while literal(z)[1]==a:
                z,_=literal(z); r+=1
                if z==1: break
            self.assertEqual((w.r,end),(r,z))
            self.assertEqual(rail_endpoint(n,a,r),z)
            self.assertEqual(frame_carry(w,n),carry_ratio(w,n))
            # At root only B can be infinite; arriving via a != 2.
            self.assertNotEqual(step(end)[1],a)
            self.assertEqual(w.phase[:2],w.g)
            self.assertNotEqual(w.g,(0,1))
        with self.assertRaises(ValueError): max_rail(1)
        # All short ordered words, including hostile a>=3.
        for length in range(1,5):
            for letters in itertools.product(range(1,5),repeat=length):
                w=Tape(letters); n,m=w.cylinder
                for x in (n,n+m,n+7*m):
                    z=x
                    for a in letters:
                        z,b=literal(z); self.assertEqual(a,b)
                    self.assertEqual(w.apply(x),z)
                with self.assertRaises(ValueError): w.apply(n+2)
                if length>1:
                    u=Tape(letters[:-1]); b=Tape(letters[-1:])
                    self.assertEqual(u.then(b),w)

    def test_frames_and_towers(self):
        for x in range(0,125):
            for h in range(1,13):
                y,N,target=tower(x,h)
                self.assertEqual(literal(y),(target,2*h))
                self.assertEqual(N,4**(h+1)*x+(4**h-1)//3+1)
                self.assertEqual(tower(x,h+1)[0],4*y+1)
                self.assertEqual((chi(4,7),chi(4,11)),(1,1))
        for a in range(1,21):
            for b in range(1,32,2):
                x=2**(a+1)*b-1
                self.assertEqual(max_rail(x),(Tape((1,)*a),2*b*3**a-1))
            for b in range(1,32):
                x=1+2*4**a*b
                w=Tape((2,)*a)
                self.assertEqual(w.apply(x),1+2*3**a*b)
                if b%4: self.assertEqual(max_rail(x)[0],w)
        # Three different frames including a rational fixed point with 11 denominator.
        fs=[Frame(Q(-1),Q(8)),Frame(Q(1),Q(24)),Frame(Q(1,253),Q(3)),Frame()]
        for n in range(3,2048,2):
            w,z=max_rail(n)
            for f,g,h in zip(fs,fs[1:]+fs[:1],fs[2:]+fs[:2]):
                l,b=frame_map(w,f,g); u=f.coord(n)
                self.assertEqual(g.realize(l*u+b),z)
                r,c=reframe(g,h)
                L,B=frame_map(w,f,h)
                self.assertEqual((r*l,r*b+c),(L,B))
        self.assertEqual([(chi(d,7),chi(d,11)) for d in (4,8,3,24)],
                         [(1,1),(1,-1),(-1,1),(-1,-1)])
        # Chart at a=8 has fixed center 1/253; reduction modulo 11 is undefined.
        self.assertEqual(253%11,0)
        self.assertEqual(reframe(Frame(1,8),Frame(1,24)),(Q(1,3),Q(0)))
        with self.assertRaises(ValueError): modq(Q(1,253),77)

    def test_pole_and_crt(self):
        for n in range(3,8192,2):
            w,z=max_rail(n)
            for k,l in product(("P","S"),repeat=2):
                e=Edge(Mark("p",0,n,k),Mark("p",w.r,z,l),w)
                sw=chart(n,k); tw=chart(z,l)
                q=Q(COEFF[tw[1]]*sw[2],COEFF[sw[1]]*tw[2])*Q(2**w.V*n,3**w.r*n+w.C)
                self.assertEqual(e.weight,Mono(q,sw[0]-tw[0]))
                self.assertEqual(tuple(e.weight.valuation(p) for p in P),tuple(v(n,p)-v(z,p) for p in P))
                if PARENT:
                    self.assertEqual(sw,PARENT.charts(n)[0 if k=="P" else 1])
                    self.assertEqual(tw,PARENT.charts(z)[0 if l=="P" else 1])
                self.assertEqual(port(z),port(w.L)*port(n)*port(e.carry))
                self.assertEqual(e.actual_shift,xorm(port(n).g,port(z).g))
                self.assertEqual(port(e.carry).vals,tuple(-a for a in (e.weight.valuation(p) for p in P)))
                s,t=e.actual_chars(); cc=e.carry_chars()
                for i,p in enumerate(P):
                    self.assertEqual(z%p,modq(w.L*n+w.beta,p))
                    if s[i]: self.assertEqual(t[i],(-1)**w.g[i]*s[i]*cc[i])
                    else: self.assertIsNone(cc[i])
        self.assertEqual(len(PHASE),60)
        for x,(e,f,t) in PHASE.items():
            self.assertEqual((chi(x,7),chi(x,11)),((-1)**e,(-1)**f))
        e=Edge(Mark("7",0,7,"S"),Mark("7",1,11,"S"),Tape((1,)))
        self.assertEqual(e.weight,Mono(Q(7,11),-1))
        self.assertEqual(tuple(e.weight.valuation(p) for p in P),(1,-1))
        self.assertEqual(e.actual_chars(),((0,-1),(1,0)))
        self.assertEqual(e.carry,Q(22,21))
        self.assertEqual(port(e.carry).vals,(-1,1))
        self.assertEqual(port(e.carry).g,(1,0))
        self.assertEqual((port(7).g,port(11).g),((0,1),(0,0)))
        self.assertEqual(e.actual_shift,(0,1))

    def test_transfer_and_gauge(self):
        # Complete initial orientation vectors with signed Laurent coefficients;
        # compare full four-component matrix action to independent Walsh route.
        for seed in range(3,1024,2):
            edges=same_rail_history(seed,limit=8,run=str(seed))
            marks={e.src for e in edges}|{e.dst for e in edges}
            vec={(m,h):{0:Q((m.n%11)-5+2*h[0]-h[1]),1:Q(1,3)} for m in marks for h in G}
            for mode in ("homogeneous","actual"):
                self.assertEqual(walsh(transfer4(edges,vec,mode)),fourier_transfer(edges,walsh(vec),mode))
                self.assertEqual(transfer4(edges,vec,mode),gauge(unweighted4(edges,gauge(vec,True),mode)))
            self.assertEqual(transfer4(edges,vec,"actual"),
                             state_gauge(transfer4(edges,state_gauge(vec),"identity")))
            # Along a performed path the weight telescopes and tape concatenates.
            if edges:
                w=Tape(()); W=Mono(Q(1)); K=Q(1); orig=edges[0].src
                for i,e in enumerate(edges):
                    if i:
                        edges[i-1].then(e)
                    w=w.then(e.w); W=W*e.weight; K*=e.carry
                    self.assertEqual(w.apply(orig.n),e.dst.n)
                    self.assertEqual(W,pole(e.dst.n,e.dst.kind)*pole(orig.n,orig.kind).inv())
                    self.assertEqual(K,carry_ratio(w,orig.n))
                self.assertEqual(K,switch_product([(e.src.n,e.w) for e in edges if e.w.r]))
                # Phase of every prefix is weighted by the genuine full rank.
                self.assertEqual(w.phase[:2],w.g)
        # Root can visibly flip homogeneous orientation without changing state.
        root=Edge(Mark("root",0,1,"P"),Mark("root",1,1,"P"),Tape((2,)))
        self.assertEqual(root.g,(1,0))
        self.assertEqual(root.actual_shift,(0,0))
        self.assertEqual(root.actual_chars(),((1,1),(1,1)))
        self.assertEqual(root.carry_chars(),(-1,1))
        self.assertEqual(root.weight,Mono(Q(1)))
        self.assertEqual(root.carry,Q(4,3))
        with self.assertRaises(ValueError): frame_carry(root.w,1)
        e=Edge(Mark("a",0,7,"S"),Mark("a",1,11,"S"),Tape((1,)))
        b=Edge(Mark("b",1,11,"S"),Mark("b",2,17,"S"),Tape((1,)))
        with self.assertRaises(ValueError): e.then(b)
        with self.assertRaises(ValueError): Edge(e.src,Mark("a",1,13,"S"),Tape((1,)))

    def test_labels_and_alias_controls(self):
        # Homogeneous sectors are not state sectors, nor rail labels.
        self.assertEqual(Tape((1,)).g,(1,1))
        self.assertEqual(Tape((2,)).g,(1,0))
        self.assertEqual(Tape((2,2)).g,(0,0))
        self.assertEqual(Tape((1,2)).g,(0,1))
        self.assertEqual(Tape((1,2)).apply(11),13)
        self.assertEqual(Tape((2,1)).apply(9),11)
        # Arbitrary fixed finite root-shadow window is indistinguishable in
        # residue and homogeneous phase, yet has a different positive source.
        for L in range(1,65):
            n=1+77*2**(2*L+1)
            w=Tape((2,)*L); z=w.apply(n)
            self.assertGreater(z,1)
            self.assertEqual((n%77,z%77),(1,1))
            self.assertEqual(w.phase,Tape((2,)*L).phase)
        # Actual odd values 7 and 11 are nonunits, outside the four state sectors.
        self.assertNotEqual(gcd(7,77),1)
        self.assertNotEqual(gcd(11,77),1)
        # Frame changes with same state cannot be misreported as a positive step.
        r=Edge(Mark("a",0,7,"S"),Mark("a",0,7,"P"),Tape(()))
        s=Edge(r.dst,Mark("a",0,7,"S"),Tape(()))
        self.assertEqual(r.then(s),(Tape(()),Mono(Q(1))))
        self.assertEqual(r.g,(0,0))

def receipt():
    e=Edge(Mark("7",0,7,"S"),Mark("7",1,11,"S"),Tape((1,)))
    # Observed census, not a probability law.
    counts={str(g):0 for g in G}
    letters={}
    for n in range(3,16384,2):
        w,z=max_rail(n)
        counts[str(w.g)]+=1
        a=w.letters[0]; letters[str(a)]=letters.get(str(a),0)+1
    return {"scope":{"rail_grid":8191,"rail_256bit_holdout":384,"short_words":340,
                     "word_replays":1020,"tower_checks":1500,"frame_grid":1023,
                     "pole_seed_grid":4095,"pole_chart_pairs":16380,"transfer_seed_grid":511,"root_shadow_lengths":64},
            "parent_comparison":bool(PARENT),
            "7_to_11":{"rank":[e.w.r,e.w.V,e.w.C],"homogeneous_phase":e.w.phase,
                       "weight":[str(e.weight.q),e.weight.e],"valuations":[e.weight.valuation(p) for p in P],
                       "units":[e.weight.unit(p) for p in P],"state_chars":e.actual_chars(),
                       "unit_chars":e.weight.sector(),"carry":str(e.carry),"carry_port":port(e.carry).__dict__,"stripped_state_sectors":[port(7).g,port(11).g],"actual_shift":e.actual_shift},
            "grid_run_sector_counts":counts,"grid_first_letter_counts":letters}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--parent",type=Path,default=Path(__file__).resolve().parent.parent/"principia_chiralitatis_septenario_undenariae"/"probe.py")
    args=parser.parse_args()
    if not args.parent.is_file():
        raise SystemExit("pinned CSU probe unavailable; supply --parent")
    spec=importlib.util.spec_from_file_location("csu_pinned_probe",args.parent)
    PARENT=importlib.util.module_from_spec(spec); spec.loader.exec_module(PARENT)
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(TransferTest)
    res=unittest.TextTestRunner(verbosity=2).run(suite)
    if not res.wasSuccessful(): raise SystemExit(1)
    print(json.dumps(receipt(),indent=2,sort_keys=True))
