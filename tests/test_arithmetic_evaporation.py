"""Source-pinned and hostile controls for EA; finite tests are not proofs."""
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from random import Random
import sys
import unittest

p=Path(__file__).resolve().parents[1]/"research/2026-12-28/principia_evaporationis_arithmeticae/evaporation.py"
spec=spec_from_file_location("ea_research",p);e=module_from_spec(spec)
sys.modules[spec.name]=e;spec.loader.exec_module(e)


def literal(m,n):
    x=2*m+1;states=[m];labels=[];P=1;H=1;C=0
    marks=[(P,H,C)]
    for _ in range(n):
        z=3*x+1;a=0
        while z%2==0:z//=2;a+=1
        C=3*C+P;P*=2**a;H*=3
        x=z;states.append((x-1)//2);labels.append(a);marks.append((P,H,C))
    return states,labels,marks


class EvaporationTests(unittest.TestCase):
    def test_literal_history_and_recovery(self):
        rng=Random(0xEAA128)
        for _ in range(128):
            m=rng.getrandbits(rng.randrange(1,65));f,r=e.history(m,24)
            states,labels,marks=literal(m,24)
            for j,v in enumerate(f):
                self.assertEqual((v.live,v.word.labels,(v.word.P,v.word.H,v.word.C)),
                                 (states[j],tuple(labels[:j]),marks[j]))
                self.assertEqual(e.inverse(v.live,v.word.labels),m)
                self.assertEqual(v.word.U,m%v.word.P)
                self.assertEqual(v.q,m//v.word.P)
                if v.live:self.assertGreaterEqual(v.strain,Q(2*v.x0,5) if j else Q(v.x0,3))
                else:self.assertEqual(v.strain,0)
            g=e.gamma_receipt(f,r,Q(3,2),Q(-2,5))
            self.assertEqual(g["B"][-1],f[-1].B)
            self.assertEqual(sum(g["positive"])-sum(g["negative"]),f[-1].strain-m)

    def test_entropy_chain_and_alias(self):
        rows=e.ensemble({1:1,6:1},3)
        self.assertEqual((rows[0]["state"],rows[1]["state"],rows[1]["record"]),(4,1,4))
        self.assertEqual(rows[1]["emission_given_state"],4)
        self.assertEqual(e.PP.turn(1)["d"],e.PP.turn(6)["d"])
        self.assertNotEqual(e.PP.turn(1)["a"],e.PP.turn(6)["a"])
        weights={j:1+(j*j%7) for j in range(45)}
        rows=e.ensemble(weights,12)
        self.assertEqual(rows[6]["state_given_record"],1)
        self.assertEqual(rows[6]["record"],rows[0]["joint"])
        self.assertEqual(rows[-1]["record_cells"],len(weights))
        for j,row in enumerate(rows):
            self.assertEqual(row["state"]*row["record_given_state"],rows[0]["joint"])
            self.assertEqual(row["record"]*row["state_given_record"],rows[0]["joint"])
            if j:self.assertEqual(rows[j-1]["state"],row["state"]*row["emission_given_state"])

    def test_cylinder_counts(self):
        M=213
        for j in range(9):
            distinct={}
            for m in range(M+1):
                f=e.history(m,j)[0][-1]
                distinct[f.word]=distinct.get(f.word,0)+1
            self.assertEqual(sum(distinct.values()),M+1)
            for word,count in distinct.items():self.assertEqual(e.cylinder_count(word,M),count)

    def test_hostile_recycling_and_root(self):
        for r in range(1,161):
            m=2**r-1;f,_=e.history(m,r)
            self.assertEqual((f[-1].word.U,f[-1].q,f[-1].live),(m,0,3**r-1))
            self.assertGreater(f[-1].strain,m)
            self.assertEqual(e.rail_capacity(m,1),r)
        f,_=e.history(7,12)
        self.assertEqual([j for j,v in enumerate(f) if not v.live],list(range(5,13)))
        self.assertEqual(f[3].q,0);self.assertEqual(f[3].live,26)
        self.assertTrue(all(v.B==-7*v.word.H for v in f[5:]))
        for a in (1,2):
            for m in range(1,800):
                k=e.rail_capacity(m,a)
                self.assertEqual(literal(m,k+1)[1][:k],[a]*k)
                self.assertNotEqual(literal(m,k+1)[1][-1],a)

    def test_direct_ports_and_paid_control(self):
        rng=Random(0xEAA129)
        for _ in range(128):
            M=rng.randrange(1,400);m=rng.randrange(M+1);n=M.bit_length()+rng.randrange(12)
            f=e.history(m,n)[0][-1];p=e.ports(n,f.word.V,M)
            out=e.decode_ports(n,f.word.V,M,f.B%2**p["binary"],f.B%3**p["ternary"])
            self.assertEqual((out["source"],out["live"],out["B"],out["word"]),(m,f.live,f.B,f.word))
        for m,n in [(1,1),(6,1),(7,3),(0,0),(1,10),(4,4),(13,4)]:
            f=e.history(m,n)[0][-1];p=e.ports(n,f.word.V,m)
            if f.q:continue
            d=e.paid_decode(f,m,p["birth"])
            self.assertEqual(d["decoded"]["B"],f.B)
            if p["birth"]:
                with self.assertRaises(ValueError):e.paid_decode(f,m,p["birth"]-1)
        f=e.history(7,3)[0][-1];p=e.ports(3,f.word.V,7);d=p["ternary"]
        mod=2**p["binary"]*3**d
        mutant=f.B+mod
        fam=e.masked_family(p["birth"],((3,d),),{"real":f.B,"mut":mutant})
        self.assertEqual(fam.rows[0][1],fam.rows[1][1])
        self.assertEqual(mutant%2**p["binary"],f.B%2**p["binary"])
        out=e.decode_ports(3,f.word.V,7,mutant%2**p["binary"],mutant%3**d)
        self.assertNotEqual(out["B"],mutant)  # unique promised canonical lift, not raw attestation
        self.assertEqual(out["B"],f.B)
        with self.assertRaises(ValueError):e.decode_ports(3,f.word.V,7,8,0)
        self.assertLess(e.ports(10,e.history(1,10)[0][-1].word.V,1)["ternary"],10)

    def test_activity_and_cap_budget(self):
        for m in (13,351,77,7,5043):
            f,_=e.history(m,65)
            n=next((j for j,v in enumerate(f) if not v.live),len(f))
            for j in range(1,n):
                a=e.activity(f[:j+1])
                self.assertEqual(a["D"],a["ones"]-a["discharges"])
                if f[j].live>=m:
                    self.assertGreater(Q(2)**(4*a["D"]),2**j)
        for m,n in ((7,5),(13,41),(351,55),(39,14),(69,17)):
            out=e.ancestor_budget(m,n); x=literal(m,n)[0]
            tables=[literal(z,n)[0] for z in range(m+1)]
            for j,r in enumerate(out):
                best=min(z for z in range(m+1) if x[j] in tables[z][:j+1])
                self.assertEqual(best,r["least"])
                self.assertEqual(tables[best][r["arrival"]],x[j])
            self.assertEqual(sum(r["innovation"] for r in out),out[-1]["spent"])
        out=e.ancestor_budget(351,52)
        self.assertEqual([(r["n"],r["least"]) for r in out if r["innovation"]],[(51,61),(52,19)])

if __name__=="__main__":unittest.main()
