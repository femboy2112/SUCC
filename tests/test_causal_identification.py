import unittest,random
from itertools import product
from fractions import Fraction as Q
from observational_succ.causal_identification import *
from observational_succ.causal_bayes import initial
from observational_succ.likelihood_geometry import exact_words
from observational_succ.talisman_carry_coherence import native_carry_pairs
from observational_succ.noncommuting_proof_transport import Instrument

def field(actions):
    n=len(actions[0][1])
    return FiniteCarrier(n,tuple(Instrument(a,tuple(o),tuple(d),(True,)*n) for a,o,d in actions),"paid source","basis")

class Identification(unittest.TestCase):
    def test_cost_basis_independent_enumeration(self):
        rng=random.Random(9127)
        for trial in range(25):
            f=field([(a,[rng.randrange(2) for _ in range(4)],[rng.randrange(4) for _ in range(4)]) for a in ("a","b")])
            costs={"a":1,"b":2}
            for budget in range(5):
                rows=[(Q(1),)*4]
                for n in range(1,budget+1):
                    for w in product(tuple(product(costs,range(2))),repeat=n):
                        if sum(costs[a] for a,_ in w)<=budget:rows.append(path_indicator(f,w))
                g=cost_geometry(f,costs,budget)
                self.assertEqual(g["rank"],rank(rows,4))
                b=tuple(x["row"] for x in g["basis"])
                self.assertTrue(all(coordinates(b,r) is not None for r in rows))
                self.assertTrue(all(path_indicator(f,x["path"])==x["row"] for x in g["basis"]))
            self.assertEqual(cost_geometry(f,costs)["rank"],experiment_geometry(f)["rank"])

    def test_zero_cost_and_bad_scope(self):
        f=field([("x",(0,0,1,1),(0,1,2,3)),("y",(0,1,0,1),(0,1,2,3))])
        g=cost_geometry(f,{"x":0,"y":0},0)
        self.assertEqual(g["rank"],4)
        self.assertEqual(target_birth(g,(0,1,1,0))["cost"],0)
        with self.assertRaises(ValueError):cost_geometry(f,{"x":0,"y":-1})
        with self.assertRaises(ValueError):acquisition(f,field([("x",(0,1),(0,1))]))

    def test_grants_and_cost(self):
        f=field([("x",(0,0,1,1),(0,0,0,0)),("y",(0,1,0,1),(0,0,0,0))])
        a=Instrument("keepx",(0,0,1,1),(0,1,2,3),(True,)*4)
        old=cost_geometry(f,{"x":1,"y":1})
        g=grant(f,(a,))
        ac=acquisition(f,g)
        self.assertEqual(ac["gain"],1)
        w=ac["witnesses"][0]
        self.assertNotEqual(*w["predictions"])
        self.assertIsNone(target_birth(old,(0,1,1,0))["cost"])
        self.assertEqual(target_birth(cost_geometry(g,{"x":1,"y":1,"keepx":1}),(0,1,1,0))["cost"],2)

    def test_compiled_macros_do_not_create_rank(self):
        f=field([("x",(0,0,1,1),(0,1,2,3)),("y",(0,1,0,1),(0,1,2,3))])
        a=macro(f,"xy",("x","y"))
        new=grant(f,(a["instrument"],))
        self.assertEqual(acquisition(f,new)["gain"],0)
        t=(0,1,1,0)
        self.assertEqual(target_birth(cost_geometry(new,{"x":1,"y":1,"xy":2}),t)["cost"],2)
        self.assertEqual(target_birth(cost_geometry(new,{"x":1,"y":1,"xy":1}),t)["cost"],1)

    def test_complementarity(self):
        f=field([("idle",(0,0,0,0),(0,1,2,3))])
        x=Instrument("readx",(0,0,1,1),(0,1,2,3),(True,)*4)
        y=Instrument("ready",(0,1,0,1),(0,1,2,3),(True,)*4)
        self.assertEqual(acquisition(f,grant(f,(x,)))["gain"],1)
        self.assertEqual(acquisition(f,grant(f,(y,)))["gain"],1)
        self.assertEqual(acquisition(f,grant(f,(x,y)))["gain"],3)
        self.assertIsNone(target_birth(cost_geometry(grant(f,(x,)),{"idle":0,"readx":1}),(0,1,1,0))["cost"])

    def test_acquisition_decision_and_cost_rejection(self):
        f=field([("x",(0,0,1,1),(0,0,0,0)),("y",(0,1,0,1),(0,0,0,0))])
        a=Instrument("keepx",(0,0,1,1),(0,1,2,3),(True,)*4)
        b=initial(f,(Q(1,4),)*4,version="v");use={n:Q(1,20) for n in ("x","y","keepx")}
        t=(0,1,1,0)
        z=acquisition_plan(f,b,t,(a,),use,{"keepx":Q(1,10)},3)
        self.assertEqual(z["choice"],("grant","keepx"));self.assertEqual(z["value"],Q(1,5))
        self.assertEqual(acquisition_plan(f,b,t,(a,),use,{"keepx":Q(1,10)},2)["choice"],("stop",None))
        self.assertEqual(acquisition_plan(f,b,t,(a,),use,{"keepx":Q(1,2)},3)["choice"],("stop",None))

    def test_exact_offset_decoder(self):
        for K in range(1,10):
            for m in range(1,K+1):
                words=tuple(w for w in exact_words(m,K) if sum(w)==K)
                for w in words:
                    r=offset_rail(w)
                    self.assertEqual(decode_offset(m,K,r["C"]%2**(K-1),K-1),w)
                    x=r["seed"]+2**(K+1)*3
                    self.assertEqual(actual_word(x,m)[0],w)
                if 1<m<K:
                    a=(1,)*(m-2)+(K-m,2);b=(1,)*(m-2)+(K-m+1,1)
                    ra,rb=offset_rail(a),offset_rail(b)
                    self.assertEqual(ra["C"]%2**(K-2),rb["C"]%2**(K-2))
                    self.assertEqual(separating_precision(a,b)["precision"],K-1)
                    with self.assertRaises(ValueError):decode_offset(m,K,ra["C"],K-2)

    def test_first_differing_prefix(self):
        for K in range(3,8):
            for m in range(2,K):
                words=[w for w in exact_words(m,K) if sum(w)==K]
                for a,b in combinations(words,2):
                    z=separating_precision(a,b)
                    self.assertNotEqual(z["left"]["C"]%2**z["precision"],z["right"]["C"]%2**z["precision"])
                    self.assertEqual(z["left"]["C"]%2**(z["precision"]-1),z["right"]["C"]%2**(z["precision"]-1))

    def test_ternary_collision_and_offset(self):
        # finite class with more words than ternary aperture possible, collision.
        seen={};pair=None
        for w in exact_words(3,12):
            if sum(w)!=12:continue
            z=offset_rail(w); t=residue(z["affine"].offset,3)
            if t in seen:pair=(seen[t],w);break
            seen[t]=w
        self.assertIsNotNone(pair)
        z=separating_precision(*pair)
        self.assertGreater(z["precision"],0)

    def test_static_controls(self):
        rows=((0,(0,0),0),(1,(0,1),1),(2,(1,0),1),(3,(1,1),0))
        self.assertEqual(static_partition(rows,(0,))["risk"],Q(1,2))
        z=static_select(rows,(0,),(1,),{1:Q(1,10)},Q(1,10))
        self.assertEqual(z["best"]["extra"],(1,))
        self.assertTrue(z["best"]["partition"]["proof"])
        q=static_select(rows,(0,),(1,),{1:Q(3,4)},1)
        self.assertEqual(q["best"]["extra"],())
        with self.assertRaises(ValueError):frozen_transfer(z["best"]["partition"],z["best"]["partition"])
        test=static_partition(((5,(2,3),1),),(0,1))
        self.assertEqual(frozen_transfer(z["best"]["partition"],test)["coverage"],0)

if __name__=="__main__":unittest.main()
