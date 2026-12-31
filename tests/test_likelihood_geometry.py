import unittest,random
from itertools import product
from fractions import Fraction as Q
from observational_succ.likelihood_geometry import *
from observational_succ.noncommuting_proof_transport import Instrument,finite_future_equivalence
from observational_succ.causal_bayes import initial,observe,advance
from observational_succ.talisman_carry_coherence import native_carry_pairs,STATES,transition

def mk(n,actions):
    return FiniteCarrier(n,tuple(Instrument(name,tuple(o),tuple(d),(True,)*n) for name,o,d in actions),"test source","basis")

class LikelihoodGeometry(unittest.TestCase):
    def test_transport_not_unpaired(self):
        ctx=Context("source","v","b")
        rows=tuple((i,*r) for i,r in enumerate(product(range(2),repeat=2)))
        a=marked_likelihood(ctx,rows,enumerate((Q(1,2),0,0,Q(1,2))))
        b=marked_likelihood(ctx,rows,enumerate((0,Q(1,2),Q(1,2),0)))
        self.assertEqual(a["prior"],b["prior"])
        self.assertEqual(a["predictive"],b["predictive"])
        self.assertNotEqual(a["kernel"],b["kernel"])
        z=marked_likelihood(ctx,rows,enumerate((1,0,0,0)))
        self.assertIsNone(z["kernel"][1])
        self.assertEqual(sum(len(f[-1]) for f in z["fibres"]),4)

    def test_refinement_and_mutation(self):
        x=refinement((0,1),((0,0),(1,0),(2,1),(3,1)),((0,Q(1,2)),(1,Q(1,2))),
                     tuple((i,Q(1,4)) for i in range(4)))
        self.assertTrue(x["consistent"]);self.assertTrue(x["equal_fibres"])
        y=refinement((0,1),((0,0),(1,0),(2,0),(3,1)),((0,Q(1,2)),(1,Q(1,2))),
                     tuple((i,Q(1,4)) for i in range(4)))
        self.assertFalse(y["consistent"]);self.assertFalse(y["equal_fibres"])
        self.assertEqual(y["defect"]["delta"],(Q(1,4),Q(-1,4)))
        # Unequal fibres CAN glue with transported nonuniform weights.
        z=refinement((0,1),((0,0),(1,0),(2,0),(3,1)),((0,Q(1,2)),(1,Q(1,2))),
                     ((0,Q(1,6)),(1,Q(1,6)),(2,Q(1,6)),(3,Q(1,2))))
        self.assertTrue(z["consistent"])

    def test_native_gamma_birth(self):
        for n in (1,2,3,4):
            z=gamma_birth_geometry(n)
            self.assertEqual(len(z["native"]["rows"]),3**n)
            self.assertTrue(all(r["refinement"]["consistent"] for r in z["levels"]))
            self.assertEqual(z["evidence"]["odds"][-1],Q(1,3**n))

    def test_pad_likelihood(self):
        for n in (1,2):
            z=affine_pad_geometry(n)
            self.assertEqual(len(z["rows"]),3**(2*n))
            for row in z["pairs"]["kernel"]:
                self.assertEqual(sum(x>0 for x in row),3**n)
            self.assertTrue(all(x[-1]==1 for x in z["conditional"]))

    def test_collatz_census_and_coset(self):
        for m,D,d in ((1,4,1),(2,5,2),(3,6,2),(2,5,3)):
            z=collatz_census(m,D,d)
            self.assertEqual(z["law_mass"],1)
        a,b=collatz_cylinder((1,2),2),collatz_cylinder((2,1),2)
        self.assertEqual(a["mass"],b["mass"])
        self.assertEqual((a["ternary_coset"],b["ternary_coset"]),(4,2))
        self.assertEqual(sum(a["conditional"]),1)
        self.assertEqual(a["evidence"]["odds"][-1],Q(1,8))

    def test_cylinder_independent_prefix(self):
        for w in exact_words(3,7):
            z=collatz_cylinder(w,3)
            for t in range(10):
                n=z["seed"]+z["modulus"]*t
                w2,end=actual_word(n,3)
                self.assertEqual(w2,w)
                self.assertEqual(end,word_map(w)(z["seed"])+2*3**3*t)
            self.assertEqual(z["conditional"][z["ternary_coset"]],1)

    def test_fisher_variable_channel(self):
        rng=random.Random(7763)
        for _ in range(60):
            def dist(n):
                x=[rng.randrange(1,9) for _ in range(n)];return tuple(Q(a,sum(x)) for a in x)
            p=dist(3);k=tuple(dist(3) for _ in p)
            v=(Q(1,7),Q(-2,7),Q(1,7))
            a=((Q(1,5),Q(-1,5),0),(0,Q(1,4),Q(-1,4)),(Q(-1,3),0,Q(1,3)))
            z=full_fisher(p,k,v,a)
            # Independent pair-score variance inside each observed column.
            D,J,q=z["D"],z["J"],z["q"]
            f=sum(J[i][o]*J[j][o]*(D[i][o]/J[i][o]-D[j][o]/J[j][o])**2/(2*q[o])
                  for i,j,o in product(range(3),repeat=3))
            self.assertEqual(f,sum(z["fibres"]))
        z=full_fisher((Q(1,2),)*2,((Q(1,2),)*2,)*2,(0,0),
                      ((Q(1),Q(-1)),(Q(-1),Q(1))))
        self.assertEqual(z["visible"],0)
        self.assertGreater(z["conditional"],0)

    def test_experiment_span_destructive(self):
        f=mk(4,[("x",(0,0,1,1),(0,0,0,0)),("y",(0,1,0,1),(0,0,0,0))])
        z=experiment_geometry(f)
        self.assertEqual(z["rank"],3)
        self.assertEqual(len(finite_future_equivalence(f)),4) # only self pairs
        a=(Q(1,2),0,0,Q(1,2));b=(0,Q(1,2),Q(1,2),0)
        self.assertEqual(predict_geometry(z,a),predict_geometry(z,b))
        self.assertEqual(z["null"],((Q(1),Q(-1),Q(-1),Q(1)),))
        self.assertEqual(experiment_metric(z,(Q(1,4),)*4,z["null"][0])["metric"],0)
        # Non-destructive read changes the likelihood span, not the prior.
        f2=mk(4,[("x",(0,0,1,1),(0,1,2,3)),("y",(0,1,0,1),(0,1,2,3))])
        self.assertEqual(experiment_geometry(f2)["rank"],4)
        self.assertGreater(experiment_metric(experiment_geometry(f2),(Q(1,4),)*4,z["null"][0])["metric"],0)
        self.assertNotEqual(predict_geometry(experiment_geometry(f2),a),predict_geometry(experiment_geometry(f2),b))

    def test_experiment_random_forward_holdouts(self):
        rng=random.Random(4817)
        for _ in range(30):
            f=mk(4,[(a,[rng.randrange(2) for _ in range(4)],[rng.randrange(4) for _ in range(4)])
                    for a in ("a","b")])
            z=experiment_geometry(f)
            for w,r in z["basis"]:
                self.assertEqual(path_indicator(f,w),r)
            for d in range(5):
                for w in product(product(("a","b"),range(2)),repeat=d):
                    r=path_indicator(f,w)
                    self.assertTrue(all(sum(x*y for x,y in zip(r,v))==0 for v in z["null"]))

    def test_actual_history_conditioning(self):
        f=mk(4,[("x",(0,0,1,1),(0,1,2,3)),("y",(0,1,0,1),(0,1,2,3))])
        b=initial(f,(Q(1,4),)*4,version="v")
        target=(0,1,1,0)
        t=transport_chart(f,b,target,"y")["chart"]
        self.assertEqual(t["kernel"],((Q(1,2),)*2,)*2)
        child=observe(advance(f,b,"x"),0)["branch"]["posterior"]
        t=transport_chart(f,child,target,"y")["chart"]
        self.assertEqual(t["kernel"],((1,0),(0,1)))
        child2=observe(advance(f,child,"y"),0)["branch"]["posterior"]
        t=transport_chart(f,child2,target,"y")["chart"]
        self.assertEqual(t["predictive"],(1,))

    def test_selected_vs_reference(self):
        r=native_carry_pairs(6,4)["rows"]
        cases=tuple((x["mark"],STATES.index(x["rail"][0]["outgoing"]),
                      STATES.index(x["rail"][2]["outgoing"])) for x in r)
        empirical=empirical_rows(cases,4,4)
        self.assertIsNone(empirical["kernel"][0])
        self.assertNotEqual(empirical["kernel"][1],transition(3)[1])
        with self.assertRaises(ValueError):empirical_rows(cases+cases,4,4)
        self.assertEqual(conditional_brier(empirical["kernel"],cases)["coverage"],1)

if __name__=="__main__": unittest.main()
