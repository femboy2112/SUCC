from fractions import Fraction as Q
from itertools import product
import random
import unittest

from observational_succ.causal_bayes import (
    law, push, reverse, compose, fisher, sufficiency, initial, advance, observe,
    target_law, innovation, tree_budget, plan, odds_gamma, sheet_bayes)
from observational_succ.cucc import Context, CouplingSheet, actual_word
from observational_succ.noncommuting_proof_transport import FiniteCarrier, Instrument
from observational_succ.talisman_carry_coherence import transition, digit, STATES
from observational_succ.talisman_existential import green_pair, current_energy
from observational_succ.talisman_entanglement import decode_address


def field(outputs, *, moves=None, enabled=None, source="finite"):
    n=len(next(iter(outputs.values())))
    return FiniteCarrier(n,tuple(Instrument(k,tuple(v),
                       tuple((moves or {}).get(k,range(n))),
                       tuple((enabled or {}).get(k,(True,)*n)))
                       for k,v in outputs.items()),source,"declared basis")


def root(f,p=None):
    return initial(f,p if p is not None else (Q(1,f.count),)*f.count,version="v1")


class CausalBayes(unittest.TestCase):
    def test_cucc_cycle(self):
        s=CouplingSheet(Context("s","v","b"),tuple((i,*xy) for i,xy in enumerate(product(range(2),repeat=2))))
        a=sheet_bayes(s,{0:Q(1,2),1:0,2:0,3:Q(1,2)})
        b=sheet_bayes(s,{0:0,1:Q(1,2),2:Q(1,2),3:0})
        self.assertEqual((a["succ"],a["fucc"]),(b["succ"],b["fucc"]))
        self.assertNotEqual(a["backward"],b["backward"])
        self.assertEqual(len(a["mark_law"]),4)

    def test_dagger_and_fisher_holdouts(self):
        rng=random.Random(310527)
        for trial in range(100):
            def dist(n):
                a=[rng.randrange(1,11) for _ in range(n)]
                return tuple(Q(x,sum(a)) for x in a)
            p=dist(4); k=tuple(dist(3) for _ in p); l=tuple(dist(2) for _ in range(3))
            q=push(p,k)
            rb=reverse(p,k); rc=reverse(q,l)
            self.assertEqual(reverse(p,compose(k,l)),compose(rc,rb))
            self.assertEqual(reverse(q,rb),k)
            v=(Q(1,7),Q(-3,7),Q(5,7),Q(-3,7))
            z=fisher(p,k,v)
            # A different conditional-variance expression via all independent pairs.
            fibre=sum(p[i]*k[i][h]*p[j]*k[j][h]*(v[i]/p[i]-v[j]/p[j])**2/(2*q[h])
                      for i,j,h in product(range(4),range(4),range(3)))
            self.assertEqual(z["input"]-z["output"],fibre)
        self.assertEqual(reverse((1,0),((1,0),(0,1))),((Q(1),Q(0)),None))
        with self.assertRaises(ValueError):
            fisher((1,0),((1,0),(0,1)),(1,-1))

    def test_sufficiency(self):
        p=(Q(1,2),Q(1,2))
        self.assertTrue(sufficiency(p,((Q(1,4),Q(1,4),Q(1,2)),
                     (Q(1,8),Q(1,8),Q(3,4))),(0,0,1))["universal_on_declared_rows"])
        self.assertFalse(sufficiency(p,((Q(1,2),Q(1,2)),(0,1)),(0,0))["sufficient"])

    def test_zero_and_guard(self):
        f=field({"read":(0,1),"unsafe":(0,1)},enabled={"unsafe":(True,False)})
        b=root(f,(1,0))
        with self.assertRaises(ValueError): advance(f,b,"unsafe")
        r=advance(f,b,"read")
        self.assertEqual(observe(r,1)["status"],"zero_predictive")
        self.assertEqual(observe(r,7)["status"],"outside_model")
        self.assertEqual(observe(r,1)["branch"]["paths"][0].origin,1)
        with self.assertRaises(ValueError): advance(field({"read":(0,1)},source="other"),b,"read")

    def test_xor_and_redundancy(self):
        f=field({"x":(0,0,1,1),"y":(0,1,0,1),"copy":(0,0,1,1)})
        b=root(f); t=(0,1,1,0); c={a.name:Q(1,20) for a in f.actions}
        self.assertIsNone(plan(f,b,t,c,1)["action"])
        self.assertEqual(plan(f,b,t,c,2)["value"],Q(1,10))
        z=tree_budget(f,b,t,lambda s:("x","copy","y")[len(s.public)],3)
        self.assertEqual(z["brier_spent"],Q(1,2))
        self.assertEqual(z["green_spent"],Q(1,8))
        for n in z["nodes"]:
            if n["receipt"]["action"] in ("x","copy"):
                self.assertTrue(all(d["innovation"]["brier"]==0 for d in n["branches"]))

    def test_backaction(self):
        f=field({"read":(0,1),"erase":(0,0)},moves={"erase":(0,0)})
        b=root(f)
        er=observe(advance(f,b,"erase"),0)["branch"]["posterior"]
        rd=observe(advance(f,er,"read"),0)["branch"]["posterior"]
        self.assertEqual(target_law(rd,(0,1)),(Q(1,2),Q(1,2)))
        self.assertEqual(tuple(p.current for p in rd.paths),(0,0))
        self.assertEqual(tuple(p.origin for p in rd.paths),(0,1))
        self.assertEqual(plan(f,b,(0,1),{"read":0,"erase":0},2)["action"],"read")

    def test_innovation_and_odds(self):
        r=innovation((Q(1,3),Q(2,3)),(Q(3,4),Q(1,4)))
        self.assertEqual(tuple(decode_address(x) for x in r["addresses"]),((0,0),(0,1)))
        self.assertEqual(r["green"],green_pair(r["delta"],r["delta"]))
        self.assertEqual(len(r["journal"]),8)
        z=odds_gamma((1,1),((Q(1,3),Q(1,4)),(Q(3,4),Q(1,2))))
        self.assertEqual(z["odds"],(1,Q(4,3),2))
        self.assertEqual(z["lane_status"],"complete")
        self.assertEqual(odds_gamma((1,1),((1,0),))["lane_status"],"support_boundary")
        self.assertEqual(odds_gamma((1,1),((Q(1,101),1),),limit=100)["lane_status"],"factor_budget")

    def test_native_carry_and_independent_census(self):
        for b in (3,5,7):
            k=transition(b)
            self.assertEqual(k,tuple(tuple(Q(sum(digit(c,s,t,b)[1]==d
            for s,t in product(range(b),repeat=2)),b*b) for d in STATES) for c in STATES))
            z=fisher((Q(1,4),)*4,k,(Q(1),Q(-1),Q(-1),Q(1)))
            self.assertGreater(z["input"],z["output"])

    def test_collatz_tree_against_enumeration(self):
        seeds=tuple(range(1,64,2)); data=tuple(actual_word(x,3) for x in seeds)
        f=field({"v0":tuple(w[0] for w,_ in data),"v1":tuple(w[1] for w,_ in data),
                 "end":tuple(x%9 for _,x in data)},source="actual odd seeds")
        t=tuple(int(x%3==0) for x in seeds); b=root(f)
        z=tree_budget(f,b,t,lambda v:("v0","v1","end")[len(v.public)],3)
        groups={}
        for (w,x),h in zip(data,t):
            groups.setdefault((w[0],w[1],x%9),[]).append(h)
        fin=sum(Q(len(g),len(t))*sum(Q(g.count(h),len(g))**2 for h in range(2))
                for g in groups.values())
        prior=tuple(Q(t.count(h),len(t)) for h in range(2))
        self.assertEqual(z["brier_spent"],fin-sum(x*x for x in prior))
        self.assertEqual(z["green_spent"],(fin-sum(x*x for x in prior))/4)

    def test_hostile_validation(self):
        for p in ((.5,.5),(2,-1),(0,0)):
            with self.assertRaises(ValueError): law(p)
        with self.assertRaises(ValueError): odds_gamma((1,1),((2,1),))
        # Pathwise budget fails: alternating 3:1 evidence returns to prior.
        z=odds_gamma((1,1),((Q(3,4),Q(1,4)),(Q(1,4),Q(3,4)))*8)
        post=tuple((o/(1+o),1/(1+o)) for o in z["odds"])
        spent=sum(innovation(a,b)["brier"] for a,b in zip(post,post[1:]))
        self.assertEqual(spent,2)
        self.assertGreater(spent,Q(1,2))


if __name__=="__main__":
    unittest.main()
