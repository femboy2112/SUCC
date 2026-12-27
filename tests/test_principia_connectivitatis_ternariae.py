import unittest
from fractions import Fraction as F
from pathlib import Path
import random, sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/
    "research/2026-12-26/principia_connectivitatis_ternariae"))
import connectivity as c

def T(x):
    y=3*x+1;a=0
    while not y%2:y//=2;a+=1
    return y,a

def direct_R(x):
    y,a=T(x)
    while y%3:y=4*y+1
    return y,a

def ordinary(x):
    trail=[x]
    while x!=1:
        x=3*x+1 if x%2 else x//2
        trail.append(x)
        if len(trail)>10000:raise AssertionError("cap")
    return trail

class ConnectivitatisTests(unittest.TestCase):
    def test_root_and_minimal_fibre(self):
        self.assertEqual(c.representative(1),(21,6))
        self.assertEqual(c.step(21)["image"],21)
        for y in range(1,600,2):
            if y%3==0:
                with self.assertRaises(ValueError):c.representative(y)
                continue
            x,a=c.representative(y)
            self.assertEqual((y,a),T(x))
            self.assertEqual(a,next(i for i in range(1,7) if (2**i*y-1)%9==0))
            for k in range(5):
                z=c.unfold(x,k);f=c.fold(z)
                self.assertEqual((f["core"],f["winding"],f["valuation"]),(x,k,a+6*k))
                self.assertEqual(c.step(z)["image"],c.step(x)["image"])
    def test_chart_bijective_and_isometric(self):
        for h in range(7):
            q=3**h;images=[c.chart(k,h) for k in range(q)]
            self.assertEqual(set(images),set(range(0,3*q,3)))
            for k,x in enumerate(images):
                self.assertEqual(c.address(x,h)["index"],k)
                self.assertEqual(c.address(x+9*q,h)["index"],k)
                if h:self.assertEqual(c.chart(k,h-1),x%(3**h))
        self.assertNotEqual(64**(c.address(3,6)["index"]+1),10)
    def test_branch_adds_one_digit(self):
        digits=[0,2,1,1,2,0]
        for a in range(1,19):
            for h in range(5):
                q=3**h
                images=[c.address_branch(k,h,a) for k in range(q)]
                self.assertEqual(set(images),set(range(digits[(a-1)%6],3*q,3)))
                for k,z in enumerate(images):
                    if h:self.assertEqual(z%q,c.address_branch(k,h-1,a))
    def test_selected_transport_and_composition(self):
        for x in range(3,14000,6):
            r=c.step(x);self.assertEqual((r["image"],r["a"]),direct_R(x))
            self.assertEqual(T(r["image"])[0],T(T(x)[0])[0])
            k=c.address(x,5)["index"]
            self.assertEqual(c.address_branch(k,5,r["a"]),c.address(r["image"],6)["index"])
            a=r["a"]
            if a==6:self.assertEqual(4*(r["image"]-21),3*(x-21))
            if a==3:self.assertEqual(2*(r["image"]+3),3*(x+3))
            if a==4:self.assertEqual(r["image"]+3,3*(x+3))
        rng=random.Random(41221)
        for _ in range(100):
            x=6*rng.randrange(10000)+3;u=x;w=[]
            for _ in range(12):u,a=direct_R(u);w.append(a)
            b=c.marked_word(x,w,9);self.assertEqual(b["end"],u)
            self.assertEqual(b["signed_carry"]["value"],b["matrix"][2]*(u-21))
            with self.assertRaises(ValueError):c.marked_word(x,[w[0]+1],2)
    def test_growth_exit_and_hostile_cylinders(self):
        for x in range(3,30000,6):
            run=c.growth_episode(x)
            self.assertTrue(all(r["image"]>r["x"] for r in run[:-1]))
            self.assertGreaterEqual(run[-1]["a"],5)
            self.assertLessEqual(run[-1]["image"],run[-1]["x"])
        self.assertEqual([r["a"] for r in c.growth_episode(63)],[1,3,3,3,3,6])
        self.assertEqual(c.growth_episode(63)[-1]["image"],1461)
        # Same arbitrary ternary address, arbitrary number of increasing a=3 steps.
        for k in range(81):
            q=3**5;m=2**35;x0=c.chart(k,4)
            x=x0+q*((-3-x0)*pow(q,-1,m)%m)
            if x<=0:x+=q*m
            self.assertEqual(c.address(x,4)["index"],k)
            u=x
            for _ in range(32):
                v,a=direct_R(u);self.assertEqual(a,3);self.assertGreater(v,u);u=v
    def test_hostile_canonical_growth_then_root_contraction(self):
        for r in range(1,40):
            q=3**7;k=(19*r)%3**6;x0=c.chart(k,6);m=2**(r+8)
            b=(2**r*(152*pow(3,-r,256)%256)-3)%m
            x=x0+q*((b-x0)*pow(q,-1,m)%m)
            if x<=21:x+=q*m
            u=x
            for a in [3]*r+[6]:
                v,b=direct_R(u);self.assertEqual(a,b)
                self.assertEqual(c.fold(u)["core"],u)
                self.assertEqual(c.core_step(u)["core_image"],v)
                u=v
            self.assertEqual(T(u)[1],5)
            self.assertEqual(c.fold(u)["core"],u)
            self.assertGreater(u,x)
            self.assertEqual(c.address(x,6)["index"],k)

    def test_folded_core_affine_word(self):
        rng=random.Random(725021)
        paid=0
        for _ in range(250):
            x=c.fold(6*rng.randrange(10**7)+3)["core"];u=x;labels=[]
            for _ in range(20):
                r=c.core_step(u);k=r["fold"]["winding"]
                paid+=k
                labels.append((r["a"],k));u=r["core_image"]
            mark=c.marked_core_word(x,labels,8)
            self.assertEqual(mark["end"],u)
            self.assertEqual(mark["signed_carry"]["value"],mark["matrix"][2]*(u-21))
            a,k=labels[0]
            with self.assertRaises(ValueError):c.marked_core_word(x,[(a,k+1)],8)
        self.assertGreater(paid,0)

    def test_causal_matrix_and_lift(self):
        X=list(range(3,2500,6));b=c.rooted_bank(X)
        self.assertEqual(b["unresolved"],[])
        p=b["parent"]
        for x,y in p.items():
            if y is not None:
                self.assertEqual(c.core_step(x)["core_image"],y)
                self.assertEqual(b["rank"][x],b["rank"][y]+1)
        o=c.ordinary_lift(b,X)
        for x in X:
            path=ordinary(x)
            self.assertEqual(c.ordinary_distance(b,x),len(path)-1)
            self.assertEqual(o["rank"][x],len(path)-1)
            for a,z in zip(path,path[1:]):self.assertEqual(o["parent"][a],z)
        for x,y in zip(X,X[::-1]):
            a=set(ordinary(x));z=set(ordinary(y));g=c.ordinary_geometry(o,x,y)
            self.assertEqual(g["distance"],len(a^z))
            u,v=c.fold(x)["core"],c.fold(y)["core"]
            g=c.geometry(b,u,v)
            self.assertEqual(g["distance"],len(set(c.ray(b,u))^set(c.ray(b,v))))
        self.assertTrue(c.rooted_bank([9],0)["unresolved"])
    def test_gamma_grounded_root_and_inverse(self):
        b=c.rooted_bank([3,9,15,63]);p=b["parent"]
        values={x:F(x-21,3) for x in p}
        q=F(1,64)
        for s in (F(1,2),F(3,2),F(2)):
            g=c.gamma_grounded(b,values,s,q)
            self.assertEqual(c.gamma_grounded(b,g,-s,q),values)
            for x in p:
                v=[values[u] for u in reversed(c.ray(b,x))]
                if v:self.assertEqual(g[x],c.GC.apply(s,q,v)[-1])
        values={x:F(x,3) for x in p}
        for s in (1,3):
            g=c.gamma_root(b,values,s,q)
            self.assertEqual(g[21],values[21])
            self.assertEqual(c.gamma_root(b,g,-s,q),values)
    def test_signed_loop_gamma_and_authentic_histories(self):
        for h in range(4):
            Q=3**h
            for s in range(1,4):
                f=c.SK.cyclic_gamma(2*Q,F(1,64),s)
                self.assertEqual(sum(f),1)
                self.assertEqual(sum((-1)**k*v for k,v in enumerate(f)),F(63,65)**s)
        sources=list(c.SK.primal_source_rows(12))
        lanes=list(c.CC.talisman_rows(12))
        Y=[15*r[1] for r in sources]; Z=[15*r[2] for r in sources]
        R=[r[1] for r in lanes]
        self.assertEqual([y+z for y,z in zip(Y,Z)],R)
        for forward,q in ((True,F(16)),(False,F(1,16))):
            a=c.GC.apply(F(1,2),q,Y,forward);b=c.GC.apply(F(1,2),q,Z,forward)
            self.assertEqual([y+z for y,z in zip(a,b)],c.GC.apply(F(1,2),q,R,forward))
            self.assertEqual(c.GC.apply(F(-1,2),q,a,forward),Y)
            self.assertEqual(c.GC.apply(F(-1,2),q,b,forward),Z)
        actual=c.GC.source_history(2,6,F(1,2))
        self.assertEqual(c.GC.apply(-F(1,2),F(16),actual["past_order"]),actual["v"])

    def test_talisman_actual_poles_primal_stride(self):
        birth=c.SK.CT.birth_bound(5)
        row=list(c.CC.talisman_rows(birth))[-1]
        n,Y,Z,_,_=list(c.SK.primal_source_rows(birth))[-1]
        self.assertEqual(15*(Y+Z),row[1])
        for x in (3,9,21,405,1365,64**6*21+21*(64**6-1)//63):
            info=c.talisman_address(row,x,4)
            self.assertEqual(info["index"],c.address(x,4)["index"])
            self.assertEqual(info["residue"]+3**5*info["quotient"],x-21)
        for k in range(12):
            for j in range(4):
                self.assertEqual(c.primal_loop_scale(21,k,j),c.SK.primal_coefficients(12*k+4)[12*k+j])
        with self.assertRaises(ValueError):c.talisman_address(next(c.CC.talisman_rows(1)),21,4)

if __name__=="__main__":unittest.main()
