"""Exact zero-seed binary vacuum and selected DU payload stress probes."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import importlib.util
import json

spec=importlib.util.spec_from_file_location(
    "cr_parent",Path(__file__).resolve().parent.parent/
    "principia_reciprocitatis_convolutionalis/probe.py")
cr=importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)
oc=cr.oc
du=oc.du


def residue(x,b):
    q=2**b
    assert x.denominator%2
    return x.numerator*pow(x.denominator,-1,q)%q


def backwards_seed(b):
    # Independent direct Fraction partial fractions (no OC polynomial).
    u=sum((16**j*cr.force(-j) for j in range((b+3)//4)),F())
    assert u.denominator%2
    return residue(u,b)


def direct_clock(N):
    u=F(0)
    for n in range(1,N+1):
        u=16*u+cr.force(n)
    return u


def branch_inverse(y,h,b):
    return ((2**(h-1)*(2*y-1)+1)*pow(3,-1,2**b))%2**b


def predict(N,b):
    h,y=cr.mark(N)
    return (y+1)//2,max(0,b-h),h


def overlap(N,b,M,c):
    d=min(b,c)
    return 2**d if (N-M)%2**d==0 else 0


def centered_overlap(N,b,M,c):
    return overlap(N,b,M,c)-1


def gram(z,w):
    return sum((F(1,4)-min((s*z-t*w)%1,(t*w-s*z)%1)
                for s,t in product(du.E,du.E)),F())


def interval_vector(z,grid):
    # Independent exact feature by explicit half-circle intervals.
    return [sum(F(int((x-s*z)%1<F(1,2)))-F(1,2) for s in du.E)
            for x in grid]


def payloads(Ns):
    n=max(Ns)
    raw,corr,anchor=du.sew([cr.force(i) for i in range(1,n+2)])
    return {N:(corr[N+1]/16)%1 for N in Ns}


def one_step(N,b,B,z,w):
    K,d,h=predict(N,b)
    assert B>=d
    g0,g1,g01=gram(z,z),gram(w,w),gram(z,w)
    D=(2**b-2**d)*g0
    A=(2**B-2**d)*g1
    W=(2**d-1)*(g1-g0)
    E=(2**b-1)*g0
    E_new=(2**B-1)*g1
    J=A+(2**d-1)*(g0+g1-2*g01)
    assert E_new-E==-D+A+W
    return dict(N=N,K=K,depth=b,predicted=d,new_depth=B,gap=h,
                E=str(E),E_new=str(E_new),loss=str(D),acquired=str(A),
                signed_work=str(W),centered_innovation_sq=str(J),
                payload_norm_before=str(g0),payload_norm_after=str(g1))


def selected_tape(N,b,m,refresh=False):
    nodes=[N]
    for _ in range(m):
        nodes.append(cr.step(nodes[-1],"C"))
    Z=payloads(nodes)
    records=[]
    for N,K in zip(nodes,nodes[1:]):
        _,d,_=predict(N,b)
        B=b if refresh else d
        records.append(one_step(N,b,B,Z[N],Z[K]))
        b=B
    return records


def matrix_at(nodes,b,weights,cut,t,Z):
    # DU-like prefix/suffix vector-valued centered aperture.
    states=[]
    for N in nodes:
        M,d=N,b
        for _ in range(t): M,d,_=predict(M,d)
        states.append((M,d))
    out=[]
    for A,B in ((range(cut),range(cut)),
                (range(cut,len(nodes)),range(cut,len(nodes))),
                (range(cut),range(cut,len(nodes)))):
        out.append(sum((weights[i]*weights[j]*gram(Z[nodes[i]],Z[nodes[j]])*
                    centered_overlap(*states[i],*states[j])
                    for i in A for j in B),F()))
    return tuple(out)


def mean_tensor(nodes,weights,cut,Z):
    return tuple(sum((weights[i]*weights[j]*gram(Z[nodes[i]],Z[nodes[j]])
                for i in A for j in B),F())
                for A,B in ((range(cut),range(cut)),
                            (range(cut,len(nodes)),range(cut,len(nodes))),
                            (range(cut),range(cut,len(nodes)))))


def history_tensor(nodes,b,cut):
    Z=payloads(nodes)
    weights=[F(1,len(nodes))]*len(nodes)
    T=[matrix_at(nodes,b,weights,cut,t,Z) for t in range(b+1)]
    drops=[tuple(a-c for a,c in zip(x,y)) for x,y in zip(T,T[1:])]
    for a,c,d in drops:
        assert a>=0 and c>=0 and a*c>=d*d
    return dict(nodes=nodes,depth=b,cut=cut,
                original_du_mean=[str(v) for v in mean_tensor(nodes,weights,cut,Z)],
                centered_matrices=[[str(v) for v in x] for x in T],
                defect_gram_matrices=[[str(v) for v in x] for x in drops])


def transfer(values):
    """Exact finite reference Haar adjoint: values indexed by residues mod 2^b."""
    q=len(values)
    b=q.bit_length()-1
    assert q==2**b
    if b==0: return list(values)
    return [sum((F(values[branch_inverse(y,h,b)],2**h) for h in range(1,b+1)),F())
            +F(values[pow(3,-1,q)],q) for y in range(q)]


def birth_word(word,extra=2):
    """Exact source-conditioned even-birth cylinder; no exponential scan."""
    H=sum(word)
    x,_,_=cr.cylinders(word)
    n=((x+1)//2)%2**H
    B=H+extra
    # Choose a finer compatible binary observation, retaining the word.
    target_n=n+2**H*(2**extra-1)
    target_u=oc.f2(target_n,B)
    m0=oc.invert_binary(oc.binary_birth,target_n,B)
    m=m0+2**B
    # Huge source address is exact as an integer, no huge chronology scan.
    N=1+(9**m-1)//8
    assert oc.binary_birth(m,B)==N%2**B==target_n
    assert cr.marked_walk(2*N-1,len(word))[0]==tuple(word)
    assert oc.f2(N,B)==target_u
    return dict(word=word,H=H,source_class=n,bits=B,binary_readout=target_u,
                exponent_class=m0,example_exponent=m,ternary_birth_depth=2*m)


def receipt():
    seeds=[dict(bits=b,backwards=backwards_seed(b),steady=oc.f2(0,b))
           for b in (4,8,16,32,64,128,256,512)]
    assert all(not r["backwards"] and not r["steady"] for r in seeds)
    addr=[]
    for N in range(1,33):
        for b in (8,16,64,128):
            u=direct_clock(N)
            z=residue(u,b)
            assert z==oc.f2(N,b)
            addr.append(dict(N=N,b=b,residue=z))
    histories=[history_tensor(list(range(B,2*B)),5,B//2) for B in (4,8,12)]
    nodes=[16]
    for _ in range(7): nodes.append(cr.step(nodes[-1],"C"))
    histories.append(history_tensor(nodes,8,4))
    return dict(parent="66e7f94371f309f5b79b1c52551bd7545fc8249c",
                seed_checks=seeds,addresses=addr,
                fixed_point_refresh=selected_tape(1,8,5,True),
                fixed_point_passive=selected_tape(1,8,5,False),
                path_31_refresh=selected_tape(16,8,10,True),
                path_31_passive=selected_tape(16,8,10,False),
                gap_words_at_even_births=[birth_word(w) for w in ((1,),(2,),(3,),
                           (1,1,1,1),(2,2,2),(1,2,1),(3,1,2))],
                actual_du_history=histories,
                scope="Exact binary clock and selected finite-aperture stress; no Collatz descent or physical action identification.")


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2))
