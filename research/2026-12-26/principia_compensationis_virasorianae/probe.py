"""Deterministic exact probes; finite checks are not the algebraic proofs."""
from fractions import Fraction as F
from itertools import product
from random import Random
import json
import compensatio as c

def run():
    rng=Random(0xC0A26);counts={};examples={}
    def count(k):counts[k]=counts.get(k,0)+1
    def sample(r,occupied=True):
        a=tuple(sorted((rng.randrange(2*r.pairs),rng.randrange(1,4)) for _ in range(rng.randrange(3))))
        gs=[() for _ in range(r.surplus)]
        labels=(("b",-1),("b",-2),("c",-1),("c",0))
        if gs and occupied:
            j=rng.randrange(len(gs));gs[j]=tuple(sorted(rng.sample(labels,rng.randrange(3))))
            if rng.randrange(2):a=tuple(sorted(a+((26+2*j+rng.randrange(2),rng.randrange(1,3)),)))
        gauge=(("b",-2),("b",-3),("c",1),("c",0),("c",-1))
        g=tuple(sorted(rng.sample(gauge,rng.randrange(3))))
        return a,tuple(gs),g
    for a in range(1,7):
        r=c.rank(a);u=c.rank(a,False)
        assert r.c==26 and (r.added-r.surplus)==5*(2-a)
        for b,f in product(range(25),repeat=2):
            if b-f==5*(2-a):
                assert b+f>=r.added+r.surplus
                assert ((b+f)==r.added+r.surplus)==((b,f)==(r.added,r.surplus))
                count("minimality_candidates")
        for R in (r,u):
            for j in range(8):
                s=sample(R);Q=lambda t:c.Q(R,t)
                assert c.apply(Q,Q(s))==c.anomaly(R,s)
                count("Q_square_holdouts")
                m=rng.randrange(-3,4)
                assert c.V.anti(Q,lambda t:c.gauge(R,"b",m,t),c.ket(s))==c.total_L(R,m,s)
                count("Q_b_holdouts")
        witness=((),((),)*u.surplus,(("b",-2),))
        assert bool(c.anomaly(u,witness))==(a!=2)
        assert c.apply(lambda t:c.Q(u,t),c.Q(u,witness))==c.anomaly(u,witness)
        count("uncorrected_mutations")
        s=((),((),)*r.surplus,(("b",-2),))
        Q=lambda t:c.Q(r,t,1)
        assert c.apply(Q,Q(s))==c.anomaly(r,s,1)!= {}
        count("intercept_mutations")
        if a>=3:
            for j in range(12):
                s=sample(r);v=c.ket(s);K=lambda t:c.K(r,t);H=lambda t:c.H(r,t);Q=lambda t:c.Q(r,t)
                assert not c.apply(K,K(s)) and not c.V.anti(K,Q,v)
                assert c.V.anti(K,H,v)==c.scale(v,c.occupation(r,s))
                count("quartet_holdouts")
                m=rng.randrange(-3,4);n=rng.randrange(-3,4)
                assert c.V.anti(K,lambda t:c.G(r,m,t),v)==c.quartet_L(r,m,s)
                assert c.V.comm(lambda t:c.quartet_L(r,m,t),lambda t:c.G(r,n,t),v)==c.scale(c.G(r,m+n,s),m-n)
                assert not c.V.anti(lambda t:c.G(r,m,t),lambda t:c.G(r,n,t),v)
                count("spin_two_partner_holdouts")
                dec=lambda t:c.add(c.K(r,t),c.retained_Q(r,t))
                assert c.add(c.retained_Q(r,s),c.A(r,s))==Q(s)
                assert c.exp_R(r,c.exp_R(r,v,-1))==v
                assert c.exp_R(r,c.apply(dec,c.exp_R(r,v,-1)))==c.full_Q(r,s)
                count("similarity_holdouts")
        for j in range(5):
            s=sample(r)
            src=c.apply(lambda t:c.fibonacci_block(a,t),c.full_Q(r,s))
            dst=c.apply(lambda t:c.fibonacci_target_Q(a,t),c.fibonacci_block(a,s))
            assert src==dst
            count("fibonacci_chain_holdouts")
    # Explicit nonzero c0 sector and nonzero chain map.
    r=c.rank(3);s=((),((("c",0),),)+((),)*(r.surplus-1),())
    v=c.fibonacci_block(3,s)
    assert any(zeros==(0,) for zeros,_ in v)
    examples["zero_mode_survives_fibonacci"]=True
    source=c.C.native_source()
    for w,q in [((2,),0),((1,3),-2),((2,2),-2),((3,1,2),5),((8,16),-1),((16,8),-1),((1,1,1),7)]:
        e=c.D.event(w,q);z=c.marked_lanes(e,source)
        assert z["record"]==e and z["raw"]["C"][-1]==e.C
        assert sum(z["innovations"])==13*e.n-e.L1
        tags=c.substitution_tags(e);assert tags[0]==e and tags[1].q==q
        count("signed_full_history_ports")
        examples[str((w,q))]={"C":e.C,"states":e.states,"innovations":z["innovations"],"gamma_debt":[str(x) for x in z["filtered_debt"]],"sigma_C":tags[1].C}
    # New independent signed seed histories, not fitted word examples.
    for _ in range(32):
        x=(2*rng.randrange(1,3000)+1)*rng.choice((-1,1));w,xs=c.D.signed_trace(x,3)
        m=c.D.GT.mark(w);U=c.D.GT.address(m)["U"];q=((x-1)//2-U)//m.P
        e=c.D.event(w,q);assert e.states==xs
        z=c.marked_lanes(e,source);assert z["ports"]["x"]==x
        count("fresh_literal_replay")
    for w in ((1,3),(2,1),(3,2)):
        e=c.D.event(w,-1)
        state=tuple((((0,1),) if i==0 else (),((),)*c.rank(a).surplus,(("b",-2),)) for i,a in enumerate(w))
        tape=[c.ket(state) if i==0 else {} for i in range(e.n+1)]
        s,rho=F(2,3),F(1,3)
        diff=c.gamma_Q(e,tape,s,rho)
        assert diff[0]=={} and diff[1] and all(not t for t in c.gamma_Q(e,diff,s,rho))
        assert diff[1]==c.scale(c.prefix_Q(w,1,state),-s*rho)
        count("gamma_nilpotence_and_offdiag")
        pt=[{k:c.D.reduce24((v,)) for k,v in t.items()} for t in tape]
        pq=c.phase_gamma_Q(e,pt,s,rho)
        assert pq[1] and all(not t for t in c.phase_gamma_Q(e,pq,s,rho))
        assert sum(map(c.charge,state))==1
        phase=c.D.zeta(3*w[0]+2)
        assert pq[1]=={k:c.D.mul24(phase,c.D.reduce24((v,))) for k,v in diff[1].items()}
        assert pq[1]!={k:c.D.reduce24((v,)) for k,v in diff[1].items()}
        assert c.phase_gamma_vec(e,c.phase_gamma_vec(e,pt,s,rho),-s,rho)==pt
        count("phase_gamma_nilpotence")
    for w,z,q,t in [((1,3),(2,2),-2,-2),((8,16),(16,8),-1,-1),((2,),(2,),0,-1),((2,),(2,),0,0)]:
        e,f=c.D.event(w,q),c.D.event(z,t);res=c.same_world(e,f,source)
        u=c.word_vacuum(w)
        for mask in range(16):
            v=c.ket((u,mask));D=lambda k:c.seam_total(e,f,res,k)
            assert not c.apply(D,c.apply(D,v));count("seam_nilpotence")
            if any(res):
                assert c.V.anti(D,lambda k:c.seam_total_H(res,k),v)==v
                count("seam_contractions")
            else:assert not c.seam_delta(res,mask)
        examples["seam_"+str((w,z,q,t))]=res
    return {"counts":counts,"examples":examples,"seed":hex(0xC0A26),
            "scope":"exact finite operator probes; algebraic theorems in manuscript; no physical inference"}

if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
